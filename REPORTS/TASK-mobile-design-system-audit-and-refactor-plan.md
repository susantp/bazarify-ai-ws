# Mobile Design System Audit and Refactor Plan

Date: 2026-09-21
Mode: PLAN_ONLY
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Branch at intake: `release-next`
HEAD at intake: `d48a513` (`merge: promote mobile P7 contract gate to release-next`)

## Problem statement

The mobile buyer app has accumulated reusable UI in several unrelated locations.
Screens mix NativeWind class strings, inline React Native styles, direct React
Native primitives, React Native Paper components, Heroicons, and local themed
components. The app needs an owned, data-driven design system that keeps visual
decisions in one place, exposes small reusable primitives and domain components,
and lets marketplace screens consume the same product, category, cart, account,
and vendor presentation patterns.

The requested outcome is an audit first, followed by a staged refactor. This
report is the audit and implementation plan; it does not change the mobile
repository.

## Consolidated requirements

The requested product and architecture requirements are:

1. Audit every mobile route, section, primitive, form control, container, and
   domain component before refactoring.
2. Replace the current scattered styling and hardcoded visual values with one
   Bazarify-owned, modular, cohesive, reusable, data-driven design system.
3. Remove NativeWind and Tailwind from the mobile project completely; use
   React Native's own styling APIs, typed tokens, and `StyleSheet.create`.
4. Keep component contracts reusable for iOS, Android, and browser through
   React Native Web compatibility and explicit platform adapters.
5. Keep the route shell, data fetching, auth/session ownership, API envelope,
   and marketplace business rules unchanged while UI is refactored.
6. Reflect product work from the vendor marketplace only through existing
   consumer/API contracts; do not duplicate backend publication, review,
   pricing, inventory, or authorization logic in mobile UI.
7. Replace the native-only slider path with an owned cross-platform carousel
   contract and verify it on native and web.
8. Keep all specialized dependencies behind local adapters where they remain
   necessary; do not create multiple styling authorities.
9. Refactor in bounded slices, run the declared repository checks and native/web
   smoke for each slice, and stop at the Brain Verification Gate before commit
   or cleanup.

This request authorizes implementation of Slice 1 below. It does not authorize
skipping verification or committing later slices without their own gate.

## Confirmed facts

### Repository and runtime

- The canonical mobile root is `/Users/apache/techbizz/bazzarify/src/mobile`.
- The checkout is clean on `release-next`; local `HEAD` and
  `origin/release-next` are `d48a513`.
- The app uses Expo SDK 54, React Native 0.81.5, React 19.1, Expo Router 6,
  TypeScript 5.9, NativeWind 4.2.6, Tailwind 3.4.17, and React Native Paper
  5.14.5. NativeWind/Tailwind are migration targets, not the target design
  system.
- `package.json` declares `start`, `android`, `ios`, `web`, `test`, `lint`,
  `format:write`, and `format:check`. Native verification must use Android or
  iOS; Expo web is not the buyer verification target.
- The app boundary remains `mobile -> consumer -> api`. This design-system
  work must not add mobile-to-backend calls or move business logic into UI.

### Current styling and component system

- `tailwind.config.js` contains only NativeWind's preset and an empty
  `theme.extend`; it has no semantic color, spacing, radius, typography,
  elevation, or motion tokens.
- `global.css` contains only Tailwind base, components, and utilities.
- `constants/Colors.ts` contains a small light/dark map, but screens also use
  raw values such as `#F05625`, `#f47d58`, `#232A50`, `#F75405`, `#A73C09`,
  `#0000`, and repeated white/black values.
- The app has 120 files using `className`, 33 files with inline `style={{ ... }}`
  objects, and only five files using `StyleSheet.create`.
- `react-native-paper` is installed but there is no `PaperProvider` in
  `app/_layout.tsx`; only five files directly use Paper (`Badge`, `Card`, or
  `Button`). Paper therefore is not currently the app-wide theme authority.
- The app has two overlapping primitive families: `components/ThemedText.tsx`
  and `components/ThemedView.tsx`, plus `components/common/StyledText.tsx`,
  `SafeAreaWrapper`, `ContentWrapper`, `ScreenHeader`, `NormalTopBar`, and
  direct `Text`/`View`/`Pressable` usage. Their responsibilities and token
  sources are not centralized.
- `components/common` mixes primitives, layout shells, input controls, modal
  content, cards, image presentation, icons, and product-domain UI. It is a
  technical dumping ground rather than a stable ownership boundary.
- Product UI is split between `components/product/*` and
  `modules/product/components/*`; cart, account, and settings have the same
  split pattern. This makes it difficult to tell whether a file is a generic
  primitive, a reusable domain component, or a screen composition.
- Several vendor mobile routes are placeholders or fixture-driven. For example,
  `app/(tabs)/vendor/[id]/categories.tsx` creates categories with
  `randomUUID()` and hardcoded labels, and the vendor home uses local image
  fixtures. These are not marketplace data contracts and must remain visibly
  separated from production buyer components.

### Route and page inventory (48 `.tsx` routes)

#### App shell and tabs

- `app/_layout.tsx`
- `app/+not-found.tsx`
- `app/(tabs)/_layout.tsx`
- `app/(tabs)/index.tsx`

#### Account and identity

- `app/(tabs)/account/_layout.tsx`
- `app/(tabs)/account/profile.tsx`
- `app/(tabs)/account/editProfile.tsx`
- `app/(tabs)/account/voucherCenter.tsx`
- `app/(tabs)/account/message/index.tsx`
- `app/(tabs)/account/message/inbox.tsx`
- `app/(tabs)/account/message/activities.tsx`
- `app/(tabs)/account/message/promotions.tsx`
- `app/(tabs)/account/order/index.tsx`
- `app/(tabs)/account/order/[status].tsx`
- `app/(tabs)/account/order/[id]/return.tsx`
- `app/(tabs)/account/setting/_layout.tsx`
- `app/(tabs)/account/setting/index.tsx`
- `app/(tabs)/account/setting/[id].tsx`
- `app/(tabs)/account/setting/address/_layout.tsx`
- `app/(tabs)/account/setting/address/create.tsx`
- `app/(tabs)/account/setting/address/edit/[uuid].tsx`

#### Guest and authentication

- `app/(tabs)/guest/_layout.tsx`
- `app/(tabs)/guest/guestAccountIndex.tsx`
- `app/(tabs)/guest/login.tsx`
- `app/(tabs)/guest/register.tsx`
- `app/(tabs)/guest/request-password-reset.tsx`
- `app/(tabs)/guest/verify-password-reset.tsx`

#### Marketplace discovery

- `app/(tabs)/categories/_layout.tsx`
- `app/(tabs)/categories/index.tsx`
- `app/(tabs)/categories/[child]/index.tsx`
- `app/(tabs)/categories/[child]/[subchild]/index.tsx`
- `app/(tabs)/categories/[child]/[subchild]/[grandchild]/index.tsx`
- `app/(tabs)/categories/flashDeal.tsx`
- `app/(tabs)/categories/popular.tsx`
- `app/(tabs)/search/_layout.tsx`
- `app/(tabs)/search/index.tsx`
- `app/(tabs)/search/[query].tsx`
- `app/(tabs)/products/[uuid].tsx`

#### Cart and checkout

- `app/(tabs)/cart/_layout.tsx`
- `app/(tabs)/cart/index.tsx`
- `app/(tabs)/cart/checkout.tsx`
- `app/(tabs)/cart/payment.tsx`
- `app/(tabs)/cart/paymentScreen/[id].tsx`

#### Vendor/store presentation

- `app/(tabs)/vendor/_layout.tsx`
- `app/(tabs)/vendor/index.tsx`
- `app/(tabs)/vendor/[id]/index.tsx`
- `app/(tabs)/vendor/[id]/categories.tsx`
- `app/(tabs)/vendor/[id]/products.tsx`

### Reusable UI inventory

#### Root and cross-cutting components

- `components/Collapsible.tsx`
- `components/HapticTab.tsx`
- `components/ThemedText.tsx`
- `components/ThemedView.tsx`
- `components/ui/IconSymbol.tsx`
- `components/ui/IconSymbol.ios.tsx`
- `components/ui/TabBarBackground.tsx`
- `components/ui/TabBarBackground.ios.tsx`

#### `components/common` (mixed ownership)

- `ChooseAddressComponent`, `ContentWrapper`, `ControlledInput`,
  `CouponComponent`, `DemoModalComponent`, `ImageSlider`, `NormalTopBar`,
  `PolygonButton`, `ProductCard`, `SafeAreaWrapper`, `ScreenHeader`,
  `StyledText`, `TextInputV1`, and `icons`.

#### Account, messages, orders, and profile

- Account inputs/actions: `AccountHeader`, `FullNameInput`,
  `FullWidthActionBtn`, `LoginFormHelperText`, `NameInput`, `NumberInput`,
  `PageTitle`, `SocialLoginButton`, `UserPasswordInput`, `UsernameInput`.
- Messages: `MessageAction`, `MessageBanner`.
- Orders: `DeliveryMileStones`, `OrderedItem`, `TimelineItem`.
- Profile: `OrderStatus`, `ProfileInfo`.

#### Cart and checkout

- `CartHeader`, `CartItem`.
- Checkout: `CheckoutAddressComponent`, `CheckoutBottomActionView`,
  `OrderDetailsComponent`, `OrderItem`, `VoucherList`.
- Payment: `CODPaymentBottomActionView`, `CODPaymentComponent`,
  `CardPaymentBottomActionView`, `CardPaymentComponent`,
  `ImePayPaymentBottomActionView`, `ImePayPaymentComponent`,
  `PaymentMethodView`.

#### Home and discovery

- `ContentGridSection`, `DeliveryBar`, `FlashDealsProductCard`,
  `SectionHeader`, `SliderItem`, `TopBar`.
- Cards: `FlashDealCard`, `HomeCategories`, `JustForYou`, `PopularItems`.
- Category module components: `CategoryCard`, `ChildCategoryHorizontal`.

#### Product and marketplace

- Product display: `AskQuestionBox`, `ProductDeliveryDetails`,
  `ProductDescription`, `ProductGenericDetails`, `ProductPageBottomView`,
  `ProductReviewBox`, `ProductScreenContainer`, `ProductSpecification`,
  `ProductVendorDetails`, `RelatedProducts`, `SpecialSaleBanner`,
  `TopSellingComponent`.
- Product module components: `PolygonFreeDelivery`,
  `ProductCouponDiscountInfo`, `ProductPriceComponent`, `ProductSlider`,
  `ProductVariantSelector`, `SingleProductCard`.
- Vendor presentation: `VendorBanner`.

#### Module-owned UI and infrastructure-facing presentation

- Account settings components: `AddressFormComponent`, `AddressListComponent`,
  `FaqScreen`, `TermsPolicyScreen`, `addressSettingScreen`, `languageScreen`,
  `notificationsSetting`, `permissionSetting`.
- Auth screen: `modules/auth/screens/LoginScreen.tsx`.
- Core UI: `AppLayout`, `BottomActionView`, `FetchingErrorComponent`,
  `InfiniteProductGrid`, `LexicalContentView`, `ThemedLoader`.
- Cart and checkout module UI/hooks: `CartHeaderActions`, cart hooks, checkout
  hook, and the payment/order action surfaces.

### Hardcoded/data-driven gaps

- `components/common/ProductCard.tsx` truncates names to 20 characters, fixes
  image dimensions to `h-48 w-48`, emits `Rs` directly, and computes grid
  width through a dynamic Tailwind class. These should be data/variant props and
  token-backed component variants.
- `components/product/ProductGenericDetails.tsx` hardcodes a five-star display,
  the review count `512`, and the copy `100% Authentic`; these are product
  contract fields or explicit fixture state, not reusable component defaults.
- Account/profile components include placeholder values such as `User User`,
  `0 WishList`, and `2 Stores Followed`.
- Vendor routes use hardcoded fixture categories, banners, random IDs, and
  follow/chat labels. Production data-driven vendor/store presentation needs a
  contract and loading/error/empty states before it is promoted into shared
  marketplace components.
- Several screens use direct utility classes such as `bg-orange-600`,
  `text-orange-600`, `border-gray-400`, `p-4`, and `gap-y-2` instead of semantic
  variants. The same visual intent is expressed with different values in
  multiple domains.
- Inline styles calculate layout from `useWindowDimensions` in the vendor home,
  and ad/image surfaces use literal pixel sizes. These should be explicit
  responsive component APIs or tokenized size variants.

## Root cause analysis

1. The app started with Expo starter themed primitives and later added NativeWind
   and domain components without a single token/provider contract.
2. Component placement follows chronology (`common`, then domain folders) rather
   than ownership and reuse level, so screen compositions and primitives share
   directories.
3. The existing product work expanded domain behavior faster than the mobile
   presentation layer; product, availability, category, cart, and vendor
   surfaces are not projected through a common UI vocabulary.
4. React Native Paper is installed as a partial component source, but its theme
   is not mounted globally, so it cannot provide consistent visual authority.
5. Data-driven content and styling decisions are mixed: API-backed values,
   fixtures, and presentation defaults are all embedded in render functions.

## Library comparison and ownership decision

| Option | Fit with current app | Strength | Cost/risk | Decision |
|---|---|---|---|---|
| NativeWind 4.2.6 plus local primitives | Already installed and configured | Cross-platform class compilation | Does not provide complete controls; current class surface is inconsistent; adds a styling layer the team wants to remove | **Retire** |
| React Native Paper 5.14.5 | Already installed; five current call sites | Mature MIT component set, Material 3 themes, iOS/Android adaptation | Material defaults may over-shape Bazarify; currently no provider; a second styling authority would deepen drift | Keep behind local adapters for controls that genuinely need it |
| Shopify Restyle 2.4.5 | Compatible in principle | Type-enforced theme and component-library primitives; MIT | Adds a second styling system beside NativeWind; migration cost is high and it does not supply the full domain kit | Do not add in the first refactor |
| Tamagui 2 | React Native 0.81+ and Expo are supported | Strong token system, reusable owned design-system package, compiler optimization | Large configuration/compiler migration; would replace rather than organize the existing stack | Re-evaluate only after the token/primitive pilot |

NativeWind is not a complete component library, and the current class-string
surface already shows that it is not meeting the desired consistency. The
recommendation is now to **remove NativeWind and Tailwind from the mobile app**
and build an owned Bazarify design-system layer with three responsibilities:

1. React Native `StyleSheet.create` and typed TypeScript tokens own layout,
   color, typography, spacing, radius, elevation, and platform variants.
2. React Native core primitives and selected Paper controls provide
   behavior-heavy building blocks behind Bazarify-owned adapters.
3. Bazarify owns the public component contracts, variants, accessibility rules,
   and all domain components; screens never import styling libraries directly.

React Native's `StyleSheet.create` provides static type checking against native
style properties and moves style definitions out of render functions. The
platform `useColorScheme` hook supplies light/dark changes without adding a
styling framework. React Native Paper may be used internally by an adapter where
it solves a control well, but screens must not import Paper or raw color tokens
directly.
If a component later needs to be copied from an MIT project, copy the smallest
source unit with its license and attribution into an owned module; do not vendor
an entire dependency or make the app depend on a remote vendor's design
decisions.

This choice is supported by the official sources: NativeWind documents
cross-platform compilation and custom theme values; React Native Paper documents
Material 3 theming and React Navigation integration and is MIT licensed; Shopify
Restyle describes a type-enforced, theme-first system; and Tamagui documents
private app-owned design-system packages and Expo/React Native support.

## Target architecture

```text
components/
  design-system/
    tokens/             # colors, spacing, radii, type, elevation, motion
    primitives/         # Box, Stack, Text, Icon, Screen, Surface, Divider
    controls/           # Button, Input, Select, Checkbox, Badge, Sheet
    feedback/           # EmptyState, ErrorState, Loader, Toast surface
    navigation/         # ScreenHeader, TabBar, BackButton, SectionHeader
    media/              # Image, Avatar, Carousel, ProductMedia
    index.ts
  domains/
    account/
    cart/
    catalog/
    checkout/
    orders/
    store/
  compositions/         # screen-level layouts only
modules/                 # data, schemas, services, hooks, domain logic
app/                     # route files that compose modules and UI
```

Rules for the target layer:

- Tokens are the only source for brand colors, spacing, radius, type scale,
  control heights, and elevations. A component may accept a typed variant or a
  controlled escape hatch, but a screen may not invent a raw value.
- Primitive components remain data-agnostic. Domain components receive typed
  view models and callbacks; they do not fetch or mutate data.
- Screen routes compose domain components and hooks. They do not contain
  repeated visual recipes or hardcoded fixture data.
- Product and marketplace components consume the existing consumer schemas.
  They surface canonical availability, price, category, image, vendor, and
  review data without taking ownership of backend rules.
- Existing auth/session and consumer-proxy boundaries remain unchanged.
- Every reusable collection uses stable API/domain keys, not generated IDs at
  render time.

## Chunked implementation plan

### Slice 0 — inventory and contracts (this report)

- Keep the mobile checkout clean and do not add dependencies.
- Record the route/component inventory, styling evidence, library decision, and
  ownership rules in this report.
- Preserve existing behavior while the design-system pilot is introduced.

### Slice 1 — native tokens, provider boundary, and NativeWind removal

- Add typed token modules for color, spacing, radii, typography, dimensions,
  elevation, motion, and state colors.
- Define a single Bazarify theme/provider boundary at the app root using
  `useColorScheme` and React Native context.
- Add `StyleSheet.create` helpers and typed variant composition utilities.
- Migrate all `className` call-sites to React Native `style` props and local
  styles, then remove NativeWind Babel/Metro/Tailwind configuration and
  dependencies. Do not leave a mixed styling authority behind.
- Make the existing `Colors` export an adapter or remove it only after all
  call-sites have migrated.
- Do not migrate screens in this slice.

### Slice 2 — primitives and interaction contracts

- Build `Box`, `Stack`, `Text`, `Surface`, `Screen`, `Divider`, `Button`,
  `Input`, `Select`, `Icon`, `Image`, `EmptyState`, `ErrorState`, and `Loader`.
- Give each component typed variants and accessibility/test IDs where needed.
- Add focused unit tests for state, disabled/loading behavior, and token usage.
- Keep Paper behind adapters if a control is reused.

### Slice 3 — navigation and form compositions

- Replace `SafeAreaWrapper`, `ContentWrapper`, `ScreenHeader`, `NormalTopBar`,
  `ThemedText`, and `StyledText` with compatibility exports backed by the new
  primitives.
- Consolidate account/auth inputs and action buttons around the new controls.
- Remove direct raw colors and repeated class recipes from migrated surfaces.

### Slice 4 — marketplace domain components

- Consolidate product cards, product media, pricing, availability, category
  cards, vendor/store header, review summary, and related-product sections.
- Reflect completed vendor product-authoring concepts in buyer projections only
  where the consumer contract exposes them: category context, attributes,
  options/variants, media, availability, and review/publication state.
- Do not invent client-side publication or review transitions. Backend/consumer
  schemas remain authoritative.

### Slice 5 — cart, checkout, account, orders

- Migrate cart line items, address forms, payment method surfaces, order status,
  timeline, messages, and settings to the same primitives and domain patterns.
- Preserve all existing data-fetching, auth, payment, and order contracts.

### Slice 6 — vendor/store fixture boundary

- Either replace fixture-driven vendor routes with real consumer contracts or
  mark them explicitly as fixture/demo surfaces under a separate module.
- Remove `randomUUID()` keys and hardcoded labels from production paths.
- Add loading, empty, error, and unavailable states using shared feedback
  components.

### Slice 7 — cleanup and enforcement

- Remove superseded component files only after import-graph and native smoke
  verification proves no references remain.
- Add lint/architecture checks for raw brand colors in screen files, direct
  Paper imports outside adapters, generated render keys, and hardcoded fixture
  data in production route files.
- Update the mobile runbook and Brain map only for durable operating changes.

## Affected modules and side effects

- Primary repository: mobile only for the first implementation slice.
- Consumer/backend contracts are read-only dependencies during UI migration;
  any contract change requires a separate cross-repo plan and schema parity
  verification.
- Auth state, route ownership, secure storage, API envelope parsing, and the
  `mobile -> consumer -> api` graph remain unchanged.
- Native bundle size and startup performance must be measured after adding any
  new provider or control implementation. No new UI library is approved by
  this audit alone.
- Existing fixture/demo routes may need separate treatment; converting them to
  production data is a product/API task, not a styling-only change.

## Coverage answer

The owned system can cover all current Bazarify UI needs without NativeWind:

- Layout and responsive spacing: `View`, `SafeAreaView`, `ScrollView`, lists,
  and typed `StyleSheet` variants.
- Typography, colors, spacing, radii, elevation, and dark mode: typed tokens
  plus a Bazarify theme context backed by React Native `useColorScheme`.
- Buttons, cards, inputs, badges, banners, headers, tabs, empty/error/loading
  states, product cards, product detail sections, cart rows, checkout actions,
  account forms, and vendor/store presentation: Bazarify-owned components.
- Press, focus, disabled, loading, hit slop, and platform feedback: React
  Native `Pressable` and other core components behind local contracts.
- Specialized behavior such as icons, animation, image caching, carousels,
  markdown, and secure storage: existing specialized packages remain behind
  Bazarify adapters; removing NativeWind does not require rewriting them.

The goal is complete coverage of the app's UI contract and visual language, not
to duplicate the React Native runtime or reimplement mature native libraries.
The migration must prove parity slice by slice before NativeWind is removed from
the dependency graph.

## Web and mobile compatibility

The shared UI target is iOS, Android, and browser. React Native Web is the
compatibility layer for the shared components: React Native's `StyleSheet` and
core primitives can be translated to browser output, while platform-specific
files or small `Platform` branches isolate real differences. The future
customer website can reuse the same Bazarify contracts, tokens, domain view
models, and React Native Web components. If that website later chooses a DOM
renderer, it should implement the same contracts in a web adapter rather than
copying marketplace business logic or visual constants.

The current slider is a concrete compatibility defect. `ImageSlider` imports
`react-native-pager-view`, whose implementation is explicitly backed by native
Android ViewPager and iOS UIPageViewController. That component must not be the
shared browser path. The replacement should be a Bazarify `Carousel` contract
with a browser-safe implementation based on React Native `ScrollView`/native
scroll behavior and a platform-specific animation adapter only where needed.
The existing `react-native-reanimated-carousel` dependency advertises web
support, but it must pass an app-level Expo web smoke before adoption; it is not
automatically the correct answer for every browser target.

Web compatibility gates for every migrated component:

- no unguarded native-only imports in the shared path;
- no `Dimensions.get()` values captured at module load for responsive layout;
- keyboard, mouse, touch, focus, and accessibility labels work in browser and
  native targets;
- stable list keys and deterministic autoplay cleanup;
- Expo web smoke plus Android/iOS smoke for the same component contract.

## Verification strategy

For each implementation slice:

1. Run `bun run format:check` and `bun run lint` from the mobile root.
2. Run the repository's Jest command in a non-watch form for focused tests; if
   the current script cannot do that, use the declared Jest binary with an
   explicit non-watch argument and record the command.
3. Run `bunx tsc --noEmit` and distinguish new findings from the known global
   baseline documented in earlier mobile reports.
4. Use the native runtime through `bun run start` plus `bun run android` or
   `bun run ios`, with the consumer BFF running at the documented port and the
   correct platform environment block active.
5. Verify representative flows: guest/auth entry, home, category, search,
   product detail with variant availability, cart, checkout/payment, account,
   and vendor/store presentation.
6. For UI edits, perform the React identity-key audit and consumer-contract
   parity audit before declaring the slice verified.
7. At the Verification Gate, present touched files, checks, residual risk, and
   stop before commit or cleanup.

## Open assumptions

- The first design-system slice should not add Restyle or Tamagui until a local
  NativeWind/token pilot demonstrates a concrete limitation.
- “Owned copy” means Bazarify-owned source and tokens, with third-party source
  copied only when necessary and accompanied by its license; it does not mean
  copying all of React Native Paper or Tamagui into the repository.
- Product-authoring fields completed in the vendor portal become buyer UI only
  through an existing consumer/API projection. This audit does not authorize
  new product publication, review, or moderation semantics.
- Native visual verification requires an available Android or iOS runtime; a
  passing type-check or Expo web render is insufficient.

## Sources consulted

- NativeWind overview: https://www.nativewind.dev/docs
- NativeWind theme values: https://www.nativewind.dev/v5/customization/theme
- React Native Paper repository and MIT license:
  https://github.com/callstack/react-native-paper
  https://github.com/callstack/react-native-paper/blob/main/LICENSE.md
- React Native Paper Material 3/navigation theming:
  https://callstack.github.io/react-native-paper/docs/guides/theming-with-react-navigation
- Shopify Restyle documentation: https://shopify.github.io/restyle/
- Shopify Restyle repository/license: https://github.com/Shopify/restyle
- Tamagui design-system guide: https://tamagui.dev/docs/guides/design-systems
- Tamagui installation requirements: https://tamagui.dev/docs/intro/installation

## Plan status

The audit is complete and Slice 1 implementation has begun after explicit user
approval. The implementation and verification evidence are recorded in
`REPORTS/TASK-mobile-design-system-slice1-implementation.md` and
`REPORTS/TASK-mobile-design-system-slice1-verification.md`. The remaining
NativeWind/Tailwind call-site migration is still separate work; every slice
must remain chunked and stop at its Verification Gate before commit or cleanup.
