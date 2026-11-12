---
name: roblox-dev-products
description: Create Roblox Developer Products for "Steal a Present!" through Open Cloud (Studio MCP) and wire them into the game safely - receipt handlers via RobuxLeaderboardService, idempotent grants, rewarded-ad rewards, ID verification, docs. Use when adding or replacing any Robux purchase (dev products, ad rewards), or when a product ID in code is 0 or a leftover Brainrot Golf ID.
---

# Roblox Developer Products (Steal a Present!)

Learned while wiring Instant Unwrap + ad unwrap (2026-11-10). Game: universe **10775433835** (group Only Bangers Studio), place 117045247135409. Work in Studio Edit mode through the Roblox Studio MCP; never start Play mode (the user playtests).

## 1. Get approval first

Creating products in the live game is outward-facing. Before any create call, show the user the exact list (name, price, description, for sale or not) and wait for a clear yes. Check what already exists first (read-only, no approval needed):

```
open_cloud_invoke GET /developer-products/v2/universes/10775433835/developer-products/creator?pageSize=50
  scopes: ["developer-product:read"]
```

## 2. Create the products

```
open_cloud_invoke POST /developer-products/v2/universes/10775433835/developer-products
  body:  {"name":"Instant Unwrap 9","description":"...","isForSale":true,"price":9}
  files: [{"name":"imageFile","path":"C:\\Users\\adria\\Desktop\\RBX\\Steal a present!\\Assets\\Event_SantaSleigh\\Render_Present_SantaGift.png"}]
  scopes: ["developer-product:write"]
```

Gotchas, in the order we hit them:
- **Scope missing** ("Scope 'developer-product:write' has not been granted" / 403 "Scope not authorized"): the user must enable it in the Studio **Assistant -> Settings -> MCP Permissions**. The game's Monetization tab is not the same thing. It may need a Studio restart, after which the `studio_id` changes: call `list_roblox_studios` again.
- **415 Unsupported Media Type** with a JSON body: the endpoint only takes `multipart/form-data`, and `open_cloud_invoke` only sends multipart when `files` is given. Always attach an `imageFile` (it becomes the product icon).
- **"not inside a directory approved for uploads"**: the user adds the folder (`...\Steal a present!\Assets`, approved 2026-11-10) under the approved upload directories in the same MCP Permissions settings. Never copy the file elsewhere to get around it.
- Names must be unique. Rate limit 3 requests/s: send at most 3 creates per message.
- The response holds `productId`. Collect every ID before editing code.

## 3. Put the IDs in the data module

IDs live in the matching `ReplicatedStorage.Shared.*Data` module (no magic numbers in scripts), e.g. `PresentData.InstantUnwrap.ProductIds[price]`, `PresentData.AdUnwrap.ProductId`. 0 = not set up (the click only warns).

Verify against Roblox in Edit mode:

```lua
local MS = game:GetService("MarketplaceService")
local PD = loadstring(game.ReplicatedStorage.Shared.PresentData.Source)() -- not require: Edit mode caches modules
for price, id in pairs(PD.InstantUnwrap.ProductIds) do
	local info = MS:GetProductInfo(id, Enum.InfoType.Product)
	assert(info.PriceInRobux == price, price)
end
```

## 4. Receipt handlers

There is ONE `ProcessReceipt`: `ServerScriptService.RobuxLeaderboardService` (ModuleScript). Never set `MarketplaceService.ProcessReceipt` elsewhere. Register per product:

```lua
for _, m in ipairs(ServerScriptService:GetChildren()) do -- two modules share the name; one is empty
	if m.Name == "RobuxLeaderboardService" and m:IsA("ModuleScript") then
		local ok, svc = pcall(require, m)
		if ok and typeof(svc) == "table" and svc.RegisterProductHandler then
			svc.RegisterProductHandler(productId, handler) -- handler(receipt) -> ProductPurchaseDecision
		end
	end
end
```

The router records "Robux spent" only on `PurchaseGranted`. It does **not** dedupe grants, so every handler must:
1. Find the player and their loaded profile (`PlayerData.Get`). Missing -> `NotProcessedYet` (Roblox retries on rejoin).
2. **Idempotent per `receipt.PurchaseId`**: keep granted IDs in the profile (Instant Unwrap + ad use `profile.UnwrapReceipts`, last 50). Already there -> return `PurchaseGranted` without granting again. The ID is saved with the same profile save as the reward.
3. Grant, add the ID, return `PurchaseGranted`.
4. If the thing bought no longer applies (e.g. the present finished during the purchase dialog), fall back to the closest valid target so the Robux isn't wasted (Instant Unwrap: most expensive other unwrapping present at the paid price or below).

Client clicks only call `MarketplaceService:PromptProductPurchase(player, id)` (server-side from a ClickDetector is fine). Never trust the client for what was bought: the receipt's `ProductId` decides.

## 5. Rewarded video ads

- The reward is a normal Developer Product (any price; we use R$9 and never prompt it for Robux).
- Server: `AdService:ShowRewardedVideoAdAsync(player, AdService:CreateAdRewardFromDevProductId(id), placementId?)`. The reward arrives through ProcessReceipt (channel `AdReward`), so it uses the same idempotent handler pattern.
- Client: offer only when `AdService:GetAdAvailabilityNowAsync(Enum.AdFormat.RewardedVideo).AdAvailabilityResult == IsAvailable`; `RegisterAdOpportunityAsync(button)` while the offer shows, `UnregisterAdOpportunity` when it hides.
- Studio can't show ads: `PresentData.AdUnwrap.StudioSimulate` grants straight away in Studio.

## 6. Finish

- Compile-check every edited script: `loadstring(script.Source)` must return a function (StealService is near the 200-local limit: put new helpers inside functions or `do` blocks, not as top-level locals).
- Update CLAUDE.md (the system's section + the "ROBUX" note in "Not built yet / open") and EconomyDesign.md with names, prices and IDs.
- Tell the user to save + publish the place, and to test one cheap purchase on a live server (Studio test purchases don't prove the live product).

## Current products (2026-11-10)

Instant Unwrap ("Instant Unwrap <price>"): 9 = 3730244124, 15 = 3730244174, 19 = 3730244185, 25 = 3730244196, 39 = 3730244250, 49 = 3730244255, 59 = 3730244259, 75 = 3730244300, 79 = 3730244305, 99 = 3730244307, 119 = 3730244350, 149 = 3730244353, 199 = 3730244359, 249 = 3730244406, 299 = 3730244414, 399 = 3730244418, 449 = 3730244456, 599 = 3730244463. Ad reward "2x Unwrap Speed (Ad Reward)" = 3730244470.

Shops (2026-11-10, IDs in CLAUDE.md "Shops (cash + Robux)"): Game Passes VIP, x2 Money, x2 Speed, +100% Luck (`RobuxShopConfig`); products 5 cash packs, Server Luck (`RobuxShopConfig`), 3 Robux trails, Snowboard, Snowmobile (`ShopConfig.RobuxProducts`). Game Passes: `POST /game-passes/v1/universes/10775433835/game-passes`, multipart + `imageFile`, scope `game-pass:write` (granted). A create can answer 500 and still succeed: list before retrying. Also live (IDs in CLAUDE.md "ROBUX"): 10 rebirth skips, 2 spin packs, offline x10, Auto Collect pass. Starter Pack is vaulted (golf IDs, unused). Steal a toy: 33 "Steal Toy <price>" products, one per price (`StealConfig.ProductIdsByPrice`). Game Passes use a different API (`/game-passes/...`, scope `game-pass:write`); check its docs before creating any.
