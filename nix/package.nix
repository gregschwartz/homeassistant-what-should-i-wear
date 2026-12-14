{
  lib,
  buildHomeAssistantComponent,
}:
let
  manifest = lib.importJSON ../custom_components/what_should_i_wear/manifest.json;
in
buildHomeAssistantComponent {
  owner = "pschmitt";
  domain = "what_should_i_wear";
  inherit (manifest) version;

  src = lib.fileset.toSource {
    root = ../.;
    fileset = ../custom_components;
  };

  meta = {
    description = "Home Assistant custom component: What Should I Wear?";
    homepage = "https://github.com/pschmitt/homeassistant-what-should-i-wear";
    changelog = "https://github.com/pschmitt/homeassistant-what-should-i-wear/releases";
    license = lib.licenses.gpl3Only;
    platforms = lib.platforms.linux;
  };
}
