# Mobile design-system Slice 15 — implementation

## Problem statement

The shared home/search top-bar action cluster used raw TouchableOpacity,
NativeWind layout classes, and hardcoded icon colors. It was not consuming the
owned design-system tokens used by the new search header.

## Scope

- Route `TopBarIcons` through owned `Box` and `Icon` primitives.
- Preserve heart/cart actions, cart navigation, and item-count badge behavior.
- Keep home and search header composition contracts intact.
- Add focused cart-action interaction coverage.

## Boundaries

- No cart state, API, navigation destination, or authentication contract
  changed.
- The broader `SearchBox` and home top-bar migration remains a later bounded
  slice.
- Remaining NativeWind call sites stay for later migrations.

