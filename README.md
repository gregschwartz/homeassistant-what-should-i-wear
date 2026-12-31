<p align="center">
  <img src="icon.png" width="96" alt="What Should I Wear? icon">
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/marketplace_repository/?owner=pschmitt&amp;repository=homeassistant-what-should-i-wear&amp;category=integration"><img src="https://my.home-assistant.io/badges/marketplace_repository.svg" alt="Open this integration in Home Assistant Marketplace"></a>
</p>

<h1 align="center">What Should I Wear?</h1>

<p align="center">Turn an hourly weather forecast into per-person advice for sandals, pants or shorts, long or short sleeves, jackets and rain protection.</p>

## Features

- **Personal profiles:** Give each household member independent temperature and rain thresholds.
- **Forecast lookahead:** Consider the current conditions and upcoming hourly forecast, six hours by default.
- **Clothing advice:** Expose sandals, pants (off means shorts), long sleeves (off means a T-shirt), jacket and rain-protection binary sensors plus a readable recommendation.
- **Wind-aware rain gear:** Advise a rain jacket instead of an umbrella in strong wind.

## Install

Use the Marketplace badge above on Home Assistant 2026.11 or later to add this
repository as a custom integration. On older versions, add it as a HACS
custom repository of type **Integration**. Install and restart Home Assistant.
The badge does not imply a public catalog listing.

## Quick start

1. Add **What Should I Wear?** under **Settings → Devices & services → Add
   integration** and select an hourly-forecast weather entity and lookahead.
2. Use **Add person** to set each person's sandals, clothing and rain thresholds.
3. Add the resulting recommendation sensor to a dashboard; for a profile named
   Alex, a native Markdown card can show the recommendation and message:

   ```yaml
   type: markdown
   content: >
     ## {{ state_attr('sensor.alex_what_to_wear', 'recommendation') }}
     {{ state_attr('sensor.alex_what_to_wear', 'message') }}
   ```

## Nix

The flake packages the integration for NixOS. Add it to
`services.home-assistant.customComponents`:

```nix
{
  inputs.what-should-i-wear.url = "github:pschmitt/homeassistant-what-should-i-wear";

  # in a NixOS module
  services.home-assistant.customComponents = [
    inputs.what-should-i-wear.packages.${pkgs.stdenv.hostPlatform.system}.what_should_i_wear
  ];
}
```

Or apply `inputs.what-should-i-wear.overlays.default` and use
`pkgs.home-assistant-custom-components.what_should_i_wear`.

## License

[GPL-3.0](LICENSE).
