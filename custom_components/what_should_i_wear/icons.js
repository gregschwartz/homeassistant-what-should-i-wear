// Icons that Material Design Icons lacks, usable anywhere as "wsiw:<name>".
const ICONS = {
  pants: "M6.3 2h11.4l.25 2.2H6.05zM5.9 5.4h12.2L20 22h-6.1L12 10.6 10.1 22H4z",
  shorts: "M5.2 4.5h13.6l.3 2.2H4.9zM4.7 7.9h14.6L21.6 19.5h-8.2L12 13.6l-1.4 5.9H2.4z",
  "long-sleeves":
    "M9 3c.3 1.8 1.4 3 3 3s2.7-1.2 3-3h1.7L20 5.2c.6.4 1 1 1.1 1.7L23 19h-3.5L17 10.5V21H7V10.5L4.5 19H1L2.9 6.9C3 6.2 3.4 5.6 4 5.2L7.3 3z",
};

const getIcon = async (name) => ({ path: ICONS[name] ?? "", viewBox: "0 0 24 24" });
const getIconList = async () => Object.keys(ICONS).map((name) => ({ name }));

window.customIcons = window.customIcons || {};
window.customIcons.wsiw = { getIcon, getIconList };
