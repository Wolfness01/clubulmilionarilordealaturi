-- Cinematic camera paths for the "OUT NOW" trailer (2026-12-02).
-- Run in a playtest from the MCP (Client datamodel). It hides every ScreenGui and the world nameplates,
-- parks the character, and flies the camera through the shots listed in BATCH.
-- The Studio MCP video capture stops at 30 s, so keep each batch under ~28 s and record one batch per take.

local BATCH = { "present", "elf", "yeti" } -- names from SHOTS below

local RS = game:GetService("RunService")
local Players = game:GetService("Players")
local V = Vector3.new
local plr = Players.LocalPlayer
local pg = plr:WaitForChild("PlayerGui")
local cam = workspace.CurrentCamera

-- camera driver ---------------------------------------------------------------
local cv = workspace:FindFirstChild("CineCam") or Instance.new("CFrameValue")
cv.Name = "CineCam"; cv.Parent = workspace
local fovv = workspace:FindFirstChild("CineFov") or Instance.new("NumberValue")
fovv.Name = "CineFov"; fovv.Value = 70; fovv.Parent = workspace
pcall(function() RS:UnbindFromRenderStep("CineCam") end)
RS:BindToRenderStep("CineCam", Enum.RenderPriority.Last.Value + 10, function()
	cam.CameraType = Enum.CameraType.Scriptable
	cam.CFrame = cv.Value
	cam.FieldOfView = fovv.Value
end)

-- hide UI + world nameplates (local only) ---------------------------------------
local function hidePlate(d)
	if d:IsA("BillboardGui") then d.Enabled = false end
end
for _, root in ipairs({ workspace.Enemy, workspace:FindFirstChild("PlotPresents") }) do
	if root then
		for _, d in ipairs(root:GetDescendants()) do hidePlate(d) end
		root.DescendantAdded:Connect(function(d) task.defer(hidePlate, d) end)
	end
end
if not workspace:GetAttribute("CineHideLoop") then
	workspace:SetAttribute("CineHideLoop", true)
	task.spawn(function()
		while true do
			for _, g in ipairs(pg:GetChildren()) do
				if g:IsA("ScreenGui") and g.Enabled then g.Enabled = false end
			end
			local ch = plr.Character
			local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
			if hrp then hrp.Anchored = true; ch:PivotTo(CFrame.new(-110, 250, -700)) end
			task.wait(0.3)
		end
	end)
end

-- helpers ---------------------------------------------------------------------
local XMIN, XMAX = -186, -35 -- inside the plot walls
local function clampX(p) return V(math.clamp(p.X, XMIN, XMAX), p.Y, p.Z) end
local function ease(t) return t * t * (3 - 2 * t) * 0.4 + t * 0.6 end

local function enemyRoot(name)
	local e = workspace.Enemy:FindFirstChild(name)
	if not e then return nil end
	for _, m in ipairs(e:GetChildren()) do
		if m:IsA("Model") and m:GetAttribute("SquadLeader") then e = m end
	end
	return e:FindFirstChild("HumanoidRootPart", true)
end

local rayParams = RaycastParams.new()
rayParams.FilterType = Enum.RaycastFilterType.Exclude
local function clear(from, to)
	rayParams.FilterDescendantsInstances = { workspace.Enemy, plr.Character, workspace:FindFirstChild("PlotPresents") }
	return workspace:Raycast(from, to - from, rayParams) == nil
end

-- pick the yaw (degrees, 0 = +Z) closest to where the enemy faces whose whole camera path is unobstructed
local function pickYaw(center, faceYaw, d0, d1, h0, h1, lookH)
	local best, bestScore
	for step = 0, 23 do
		local yaw = faceYaw + step * 15
		local ok = true
		for _, k in ipairs({ 0, 0.5, 1 }) do
			local d = d0 + (d1 - d0) * k
			local h = h0 + (h1 - h0) * k
			local p = center + V(math.sin(math.rad(yaw)) * d, h, math.cos(math.rad(yaw)) * d)
			if p.X < XMIN or p.X > XMAX or not clear(center + V(0, lookH, 0), p) then ok = false break end
		end
		if ok then
			local off = math.abs(((step * 15 + 180) % 360) - 180)
			if not best or off < bestScore then best, bestScore = yaw, off end
		end
	end
	return best or faceYaw
end

-- enemy shot: camera moves from d0 to d1 studs away (heights h0..h1), sweeping `sweep` degrees, looking at lookH
local function enemyShot(name, dur, fov, fov2, d0, d1, h0, h1, lookH, sweep)
	return { dur = dur, fov = fov, fov2 = fov2, setup = function()
		local hrp = enemyRoot(name)
		local c = hrp.Position
		local lv = hrp.CFrame.LookVector
		local faceYaw = math.deg(math.atan2(lv.X, lv.Z))
		local yaw = pickYaw(c, faceYaw, d0, d1, h0, h1, lookH)
		return function(e)
			local live = hrp.Position
			local d = d0 + (d1 - d0) * e
			local a = math.rad(yaw + sweep * (e - 0.5))
			local p = c + V(math.sin(a) * d, h0 + (h1 - h0) * e, math.cos(a) * d)
			return clampX(p), live + V(0, lookH, 0)
		end
	end }
end

local rank = { Uncommon = 1, Rare = 2, Epic = 3, Legendary = 4, Mythic = 5, Godly = 6, Secret = 7, Divine = 8, Celestial = 9, Ancient = 10 }
local function presentScore(m)
	local s = 0
	for r, v in pairs(rank) do if m.Name:find(r .. "Present") then s = v end end
	if not m.Name:find("_Default_") then s += 20 end -- mutated presents first
	return s
end

local SHOTS = {
	gate = { dur = 4.2, fov = 70, setup = function()
		return function(e)
			local p = V(-110, 370, 135):Lerp(V(-110, 372, 520), e)
			return p, p + V(0, -1.2, 40)
		end
	end },
	-- waits for a fresh present (they despawn in 12-18 s) and orbits it low
	present = { dur = 4.2, fov = 55, setup = function()
		local pp = workspace.PlotPresents
		local got
		local conn = pp.ChildAdded:Connect(function(m)
			if not got or presentScore(m) > presentScore(got) then got = m end
		end)
		local t = os.clock()
		while os.clock() - t < 6 and not (got and presentScore(got) >= 20) do task.wait(0.1) end
		conn:Disconnect()
		got = got or pp:GetChildren()[1]
		task.wait(0.5) -- let it pop in
		local c = got:GetPivot().Position
		local yaw = pickYaw(c, 180, 12, 9, 3, 4.5, 2)
		return function(e)
			local a = math.rad(yaw - 40 + 80 * e)
			local d = 12 - 3 * e
			return clampX(c + V(math.sin(a) * d, 2.5 + 2 * e, math.cos(a) * d)), c + V(0, 2.2, 0)
		end
	end },
	elf = enemyShot("SK_Enemy_EvilElf", 4, 55, 50, 40, 15, 3, 5, 6, 20),
	corridor = { dur = 4.2, fov = 75, setup = function()
		return function(e)
			local p = V(-110, 420, 3420):Lerp(V(-110, 392, 3820), e)
			return p, p + V(0, -14, 60)
		end
	end },
	yeti = enemyShot("SK_Enemy_IceYeti", 4.4, 55, 48, 34, 22, 4, 7, 9, 50),
	krampus = enemyShot("SK_Enemy_Krampus", 4, 60, 46, 50, 26, 2, 4, 13, 20),
	frostbird = enemyShot("SK_Enemy_FrostBird", 4, 62, 55, 32, 22, 1.5, 1.5, 18, 25),
	walrus = enemyShot("SK_Enemy_Walrus", 4, 60, 50, 55, 34, 2, 5, 18, 30),
	santa = enemyShot("SK_Enemy_Santa", 4.6, 60, 44, 75, 38, 1.5, 6, 20, 15),
	bases = { dur = 4.6, fov = 60, setup = function()
		return function(e)
			local x = -215 + 205 * e
			return V(x, 392, 72), V(x + 12, 378, 8)
		end
	end },
	advent = { dur = 4.4, fov = 55, setup = function()
		local c = V(-111, 381, 77)
		return function(e)
			local a = math.rad(140 + 80 * e)
			return c + V(math.sin(a) * 30, 6 - 2 * e, math.cos(a) * 30), c
		end
	end },
	treadmill = { dur = 3.8, fov = 55, setup = function()
		local c = V(-110, 378, 44)
		return function(e)
			local a = math.rad(-50 + 60 * e)
			return c + V(math.sin(a) * 16, 5, math.cos(a) * 16), c
		end
	end },
	finale = { dur = 6.5, fov = 70, setup = function()
		return function(e)
			return V(-110, 376, 190):Lerp(V(-110, 480, 440), e), V(-110, 380, 40):Lerp(V(-110, 378, 10), e)
		end
	end },
}

-- runner ----------------------------------------------------------------------
local PREROLL = 0.8
local function run(name)
	local def = SHOTS[name]
	local f = def.setup()
	fovv.Value = def.fov
	local p0, l0 = f(0)
	cv.Value = CFrame.lookAt(p0, l0)
	task.wait(PREROLL)
	local t0 = os.clock()
	while true do
		local u = math.clamp((os.clock() - t0) / def.dur, 0, 1)
		local e = ease(u)
		local p, l = f(e)
		cv.Value = CFrame.lookAt(p, l)
		if def.fov2 then fovv.Value = def.fov + (def.fov2 - def.fov) * e end
		if u >= 1 then break end
		RS.RenderStepped:Wait()
	end
end

-- shared.CineBatch({ "krampus", "santa" }) starts another batch from a later MCP call
shared.CineBatch = function(list)
	workspace:SetAttribute("CineDone", false)
	task.spawn(function()
		task.wait(1.5)
		local log = {}
		for _, n in ipairs(list) do
			local ok, err = pcall(run, n)
			table.insert(log, ok and n or ("ERR " .. n .. ": " .. tostring(err)))
		end
		workspace:SetAttribute("CineLog", table.concat(log, ","))
		workspace:SetAttribute("CineDone", true)
	end)
	return "started " .. table.concat(list, ",")
end
return shared.CineBatch(BATCH)
