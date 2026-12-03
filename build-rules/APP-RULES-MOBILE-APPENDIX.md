# App rules: appendix (mobile only)

The P0 and P1 rules of the `app-best-practices` rulebook (Headless plugin 3.76.5), generated from its `rules.json`
(regenerate with `tools/gen_appendix.py`). P0 blocks release (a broken or dead control, lost or leaked data, a page that
does not render); P1 is fixed before release. The rulebook's `references/<area>.md` explains each rule and its fix.
With UnifyApps Headless, `/ua:app-config-review` checks these; other AIs use this list as their checklist.


## MOBILE (127)

| Sev | Rule | Id |
|---|---|---|
| P0 | Don't deep-link to a bottom-tab-hosted page; `matrix://<slug>` can't reach it | `dont-deep-link-bottom-tab` |
| P0 | Never put `onClick` on a Stack or an Icon; it is dead on native | `never-put-onclick-stack-icon` |
| P0 | Wire `onChange` on every TextInput, or typed text silently drops | `wire-onchange-textinput-typed-text` |
| P0 | Keep inputs out of Repeatable rows; they render but never take taps | `keep-inputs-out-repeatable-rows` |
| P0 | Give every input a keyboard-aware ancestor so the focused field never sits behind the keyboard | `give-input-keyboard-aware-ancestor` |
| P0 | Set explicit width and height on Camera, PhotoBooth, QRCode, PDFViewer and Iframe; unsized they render nothing | `set-explicit-width-height-camera` |
| P0 | Never leave empty-string style values like `borderRadius {all:""}`; they throw on every render | `never-leave-empty-string-style` |
| P0 | Give body content that can outgrow the screen one scroll owner; the page body doesn't scroll | `give-body-content-outgrow-screen` |
| P0 | Treat two pages that resolve to the same path pattern as P0 on mobile; the native router blanks the whole app before any page mounts | `treat-two-pages-resolve-same` |
| P0 | Open a BottomSheet with controlDrawer {drawerId, operation}; controlBottomSheet and controlBlockMethod open save fine and do nothing | `open-bottomsheet-controldrawer-drawerid-operation` |
| P0 | Wire Button taps on onClick; Button.onPress never fires on native | `wire-button-taps-onclick-button` |
| P0 | Use only PIE, GAUGE or LINE charts on native; BAR and COLUMN render nothing and other types draw as a pie | `pie-gauge-line-charts-native` |
| P0 | Keep Button, IconButton and ButtonGroup sizes to xs, sm, md, lg on mobile; a theme size like xl throws and blanks the page | `keep-button-iconbutton-buttongroup-sizes` |
| P0 | Write a mobile Calendar defaultDate as an ISO timestamp; a date like 14/09/2026 crashes the block | `write-mobile-calendar-defaultdate-iso` |
| P0 | Never set Camera recording autoRecord true on mobile; it hides the shutter and records nothing | `never-set-camera-recording-autorecord` |
| P0 | Use only listed Container layouts on mobile; an unknown variant renders nothing when published | `listed-container-layouts-mobile-unknown` |
| P0 | Use Drawer variant card with slots on mobile; page variant or absent renders nothing | `drawer-variant-card-slots-mobile` |
| P0 | Bind a mobile EventsCalendar to the event list, not the envelope, and don't use web view names like timeGridWeek | `bind-mobile-eventscalendar-event-list` |
| P0 | Give a mobile Modal a close control when hideOnClickOutside is false; it draws no close and ignores Android back | `give-mobile-modal-close-control` |
| P0 | Use Modal variant card on mobile; variant page opens a dialog that only spins | `modal-variant-card-mobile-variant` |
| P0 | Write literal values under a Scanner's capture group; a {{ }} there is read as text and nothing is scanned | `write-literal-values-under-scanners` |
| P0 | Wire a control to the Scanner capture method when autoCapture is off, or no scan ever happens | `wire-control-scanner-capture-method` |
| P0 | Give a SwipeableButton a width and a size from xs to lg; out of range the track disappears and no swipe completes | `give-swipeablebutton-width-size-xs` |
| P0 | Always store a mobile Tabs tabItemAppearance; without it the whole Tabs block throws and is blank | `always-store-mobile-tabs-tabitemappearance` |
| P1 | No list nested inside a list that scrolls the same way | `list-nested-inside-list-scrolls` |
| P1 | Never put a Repeatable with `content.scrollable` true or unset inside a Scrollable | `never-put-repeatable-content-scrollable` |
| P1 | Keep exactly one scroll owner per axis | `keep-exactly-one-scroll-owner` |
| P1 | Give every scroll container a bounded height from a parent; `h-full` on the scroll block itself is correct | `give-scroll-container-bounded-height` |
| P1 | Never use `flex:1` or `h-full` along the scroll axis inside a scroll region; use `flexGrow` | `never-flex-1-h-full` |
| P1 | Apply the no-relative-height rule to every descendant of the scroll owner, slot contents included | `apply-relative-height-rule-descendant` |
| P1 | Don't flag fixed pixel heights inside a scroll region; only relative heights collapse | `dont-flag-fixed-pixel-heights` |
| P1 | Never flag a `Scrollable` directly under `root_id` as double-nesting the body | `never-flag-scrollable-directly-under` |
| P1 | Set the BottomSheet's `appearance.behaviour.scrollableBody: false` when it holds a Repeatable | `set-bottomsheets-appearance-behaviour-scrollablebody` |
| P1 | Don't expect `overflow` on a Container, or Stack `overflow` beyond its sheet's scroll tokens, to scroll | `dont-expect-overflow-container-stack` |
| P1 | Wrap Typography in a Pressable to make text tappable | `wrap-typography-pressable-make-text` |
| P1 | Put `keyboardConfig` only on a Stack or Scrollable, never on one with `linearGradient` or `blurConfig` | `put-keyboardconfig-stack-scrollable-never` |
| P1 | In a BottomSheet set `appearance.behaviour.keyboardAvoidance: true`, never `keyboardConfig`; tall sheets keep `scrollableBody` on | `bottomsheet-set-appearance-behaviour-keyboardavoidance` |
| P1 | Pick blocks only from the 71-block native catalog | `pick-blocks-71-block-native` |
| P1 | Give every BottomSheet a height: explicit, snap points, or `h-auto` | `give-bottomsheet-height-explicit-snap` |
| P1 | Never pass a `data:` URI to an Iframe | `never-pass-data-uri-iframe` |
| P1 | Use the same map form across `borderWidth`, `borderStyle` and `borderColor` | `same-map-form-across-borderwidth` |
| P1 | Never set `backgroundColor` and `backgroundImage` on one block | `never-set-backgroundcolor-backgroundimage-one` |
| P1 | Write numeric styles as numbers, `bottom:8`, never px strings | `write-numeric-styles-numbers-bottom` |
| P1 | Never bind `deviceContext`; use the `userContext['context']` mirror | `never-bind-devicecontext-usercontext-context` |
| P1 | Give every tappable visible press feedback through a Pressable's `appearance.interactions`; no events on Stack, Icon, Typography | `give-tappable-visible-press-feedback` |
| P1 | Keep one scroll owner per axis; no same-axis Scrollable or scrolling Stack inside another scroller | `keep-one-scroll-owner-axis` |
| P1 | Give every input a working keyboard-aware ancestor: `keyboardConfig` Stack or Scrollable, Modal, or avoiding BottomSheet | `give-input-working-keyboard-aware` |
| P1 | Clip a fixed scrolling BottomSheet with `contentContainerStyle` `overflow: hidden`; drop the radius and colour keys it ignores | `clip-fixed-scrolling-bottomsheet-contentcontainerstyle` |
| P1 | Give every sheet-closing action a `runCondition` reading that sheet's `{{ <id>.state.open }}` | `give-sheet-closing-action-runcondition` |
| P1 | Never nest a scrolling Repeatable inside a same-axis scroller; give the list its own scroll | `never-nest-scrolling-repeatable-inside` |
| P1 | Never put a visibility condition on a virtualized list; collapse it with a bound `maxHeight` | `never-put-visibility-condition-virtualized` |
| P1 | Bind an `INFINITE` list's `content.data` and `addOns.page.total` to the source, with `content.scrollable: true` | `bind-infinite-lists-content-data` |
| P1 | Give a `PAGE`-paged Repeatable a `goToPage` control, or switch it to `INFINITE` | `give-page-paged-repeatable-gotopage` |
| P1 | Store `additional.customCSS` on mobile as one strict JSON object, or clear it | `store-additional-customcss-mobile-one` |
| P1 | Decide which single block owns the scroll before judging any height | `decide-single-block-owns-scroll` |
| P1 | Put `keyboardConfig: {"type": "scroll"}` on the vertical scroll owner, else the nearest Stack holding the inputs | `put-keyboardconfig-type-scroll-vertical` |
| P1 | Read the block's native sheet, per `app-native` § Sheets on a native target | `read-blocks-native-sheet-app` |
| P1 | Fill the iOS usage texts and Android permission list in native client settings for each capability used (camera, mic, location, photos) | `fill-ios-usage-texts-android` |
| P1 | Give every camera, mic and location use a denied path: Open Settings that works on iOS and Android, a re-check on focus, and a fallback | `give-camera-mic-location-denied` |
| P1 | Make emailed or texted links (reset, invite, verify) open the app: set the app link or domain and map the token to a page path input | `make-emailed-texted-links-reset` |
| P1 | For push, store a device token per user on permission grant, drop it on logout, and open the target page on tap | `push-store-device-token-user` |
| P1 | On iPhone an onSuccess can read stale data; branch navigation on a field that always exists, or navigate from the tap's own chain | `iphone-onsuccess-read-stale-data` |
| P1 | Drive wizard steps with containers switched by a page variable; the change-tab action does not switch Tabs on a physical iPhone | `drive-wizard-steps-containers-switched` |
| P1 | Offset the last row and floating buttons above a floating tab bar by its height plus the bottom inset so they stay tappable | `offset-last-row-floating-buttons` |
| P1 | Check Form field types and block options against the native sheets; editor, rich text, rating, key-value, JSON, vertical Tabs fail on device | `check-form-field-types-block` |
| P1 | Put only top-level PAGE items, at most 5, in a mobile app's menu; groups, URLs, modules and actions are dropped | `put-top-level-page-items` |
| P1 | Set the current-row variable before controlDrawer show in the same chain, or the sheet shows the previous row | `set-current-row-variable-before` |
| P1 | Replace web-only blocks on native (Password, Stepper, Kanban, RichText, Slider, Timeline, Menu); they save and render nothing | `replace-web-blocks-native-password` |
| P1 | Use KeyValue only to show values on native; its inline value editor is stubbed out | `keyvalue-show-values-native-inline` |
| P1 | Confirm the client's build ships a gated block (DISABLE_BLOCK_*, camera family) before a screen depends on it | `confirm-clients-build-ships-gated` |
| P1 | Never bind currentItem in a list row; it does not exist and the evaluator throws | `never-bind-currentitem-list-row` |
| P1 | Guard every bound path in a list or row with a default (// [], ?? ''); an undefined path toasts per row and a throw blanks the template | `guard-bound-path-list-row` |
| P1 | Open MobileContextualDialog only from its trigger slot; show, hide and toggle actions on it are dead | `open-mobilecontextualdialog-trigger-slot-show` |
| P1 | Use https:// for every link, image, iframe and API a mobile page calls; release builds block http:// | `https-link-image-iframe-api` |
| P1 | Never read b_<list>['instances'] in a page function or via Object.values, Object.keys or .length; it is empty on the phone | `never-read-b-list-instances` |
| P1 | Give every native customStyles a matching additional.customCSS JSON text; without it the phone drops the style | `give-native-customstyles-matching-additional` |
| P1 | Never put a {{ }} expression inside native custom style JSON; the phone does not evaluate it and shows a parse toast | `never-put-expression-inside-native` |
| P1 | Give a mobile Image a numeric height, never a word like Auto; a word stretches it over the screen | `give-mobile-image-numeric-height` |
| P1 | Don't rely on app header or footer code, injected script or a vendor tag on a mobile app; none of it runs | `dont-rely-app-header-footer` |
| P1 | Set both range defaults on a Calendar range picker; with one missing it breaks or draws nothing | `set-both-range-defaults-calendar` |
| P1 | Never put a SingleSelect inside a BottomSheet on mobile; it closes without selecting. Use Pressable option rows | `never-put-singleselect-inside-bottomsheet` |
| P1 | Never build approve or reject on SwipeableStack's swipeLeft or swipeRight methods; they are dead. Use OnSwipeItem | `never-build-approve-reject-swipeablestacks` |
| P1 | Upload mobile app icons, adaptive icons and splash logos as PNG; an SVG saved there fails the native build much later | `upload-mobile-app-icons-adaptive` |
| P1 | Mirror every appearance.customStyles object as JSON text in additional.customCSS; without it the phone deletes the style at load | `mirror-appearance-customstyles-object-json` |
| P1 | Use a Button with a navigate action instead of an Alert linkUrl or a markdown link; on the phone both tap to nothing | `button-navigate-action-instead-alert` |
| P1 | Gate a mobile ButtonGroup's initially selected option's onClick with a runCondition; it runs once when the group appears | `gate-mobile-buttongroups-initially-selected` |
| P1 | Give a mobile dateRange Calendar both defaultStartDate and defaultEndDate, or a span cannot be picked | `give-mobile-daterange-calendar-both` |
| P1 | Remove a Card's seeded minWidth 360px when it sits in a row; it overflows the phone | `remove-cards-seeded-minwidth-360px` |
| P1 | Keep a mobile Carousel indicator's label object present; unsetting it throws and unmounts the carousel | `keep-mobile-carousel-indicators-label` |
| P1 | Resolve disabled bindings to real booleans on mobile; a "false" string disables the block | `resolve-disabled-bindings-real-booleans` |
| P1 | Keep hideOnClickOutside true on a bottom Drawer; otherwise a pulled-away sheet can't be reopened | `keep-hideonclickoutside-true-bottom-drawer` |
| P1 | Set a mobile Drawer's position bottom explicitly, a phone-size width on side drawers, and no h-full on a bottom sheet | `set-mobile-drawers-position-bottom` |
| P1 | Don't put a Button or other tappable inside a tap-to-flip FlippableCard; the card takes every tap | `dont-put-button-other-tappable` |
| P1 | Make a FloatingActionButton a direct child of the page root sized h-full; gate it by visibility, not disabled | `make-floatingactionbutton-direct-child-page` |
| P1 | Make mobile customCSS JSON strict: no comments, no trailing commas, numbers not "16px" strings | `make-mobile-customcss-json-strict` |
| P1 | Wire a mobile Link to a navigate onClick for in-app paths; a /path url can't open on the phone | `wire-mobile-link-navigate-onclick` |
| P1 | Put a Scrollable in a mobile Modal's body when it holds a list; the dialog clips at 90% and does not scroll | `put-scrollable-mobile-modals-body` |
| P1 | Give every BottomSheet snap point a non-zero value; an empty row is dropped and snapToIndex then throws | `give-bottomsheet-snap-point-non` |
| P1 | Write PhotoBooth and Stories video durations in milliseconds; 30 leaves the recording uncapped | `write-photobooth-stories-video-durations` |
| P1 | Don't pair PhotoBooth showImagePreview with the photoCrop add-on; Save can't produce a usable photo | `dont-pair-photobooth-showimagepreview-photocrop` |
| P1 | Bind a mobile PinInput length to a number; null or text builds zero cells | `bind-mobile-pininput-length-number` |
| P1 | Store a Pressable's children in content.blockIds as an array, and set direction before alignItems or justifyContent | `store-pressables-children-content-blockids` |
| P1 | Don't put a stateful input or Form inside a Pressable with interactions and a bound style; it remounts and loses state | `dont-put-stateful-input-form` |
| P1 | Keep a QRCode's encoded text short, an id or short URL; past about 2,300 bytes the block disappears | `keep-qrcodes-encoded-text-short` |
| P1 | Keep checkbox, radio and text input sizes to sm or md and input variants to outlined, solid or ghost on mobile | `keep-checkbox-radio-text-input` |
| P1 | Don't set bounces false on a list or Scrollable that wires onPullDown; iOS pull-to-refresh stops working | `dont-set-bounces-false-list` |
| P1 | Declare a page variable that seeds a list as array, not object; an object variable drops a JSON array | `declare-page-variable-seeds-list` |
| P1 | Make a page-owning mobile Repeatable scroll with content.scrollable true and flex 1, never styles.overflow | `make-page-owning-mobile-repeatable` |
| P1 | Resume a Scanner with pauseAfterScan and ignoreDuplicateCodes from a button, not only onScan, or it stays paused | `resume-scanner-pauseafterscan-ignoreduplicatecodes-button` |
| P1 | Give a Scrollable a bounded height (flex 1 in a sized parent) and size its children to content, never h-full or flex 1 | `give-scrollable-bounded-height-flex` |
| P1 | Use keyboardConfig type scroll on a Scrollable; keyboardAvoidingView and sticky do nothing there | `keyboardconfig-type-scroll-scrollable-keyboardavoidingview` |
| P1 | Give a Signature pad a height or minHeight; with none it renders nothing and takes no touch | `give-signature-pad-height-minheight` |
| P1 | Give every mobile SingleSelect option a label and keep optionsType set in the exact case | `give-mobile-singleselect-option-label` |
| P1 | Point a mobile StepperV2 defaultStepValue at a real step value when replacing the seeded steps; the seed carries step1 | `point-mobile-stepperv2-defaultstepvalue-real` |
| P1 | Keep mobile tab values unique and don't restrict the default tab with permissions | `keep-mobile-tab-values-unique` |
| P1 | Don't put a scrollable Repeatable in a pane of a Tabs strip that has a header slot; it is a second same-axis scroller | `dont-put-scrollable-repeatable-pane` |
| P1 | Set showKeyboardOnFocus false on any TextInput whose value is picked from a sheet on focus | `set-showkeyboardonfocus-false-textinput-whose` |
| P1 | Give a countUp Timer a real endValue and startValue 0; the seeded countdown values expire on the first tick | `give-countup-timer-real-endvalue` |
| P1 | Keep controls on a Video that must be heard; showControls false mutes it on the phone | `keep-controls-video-heard-showcontrols` |
| P1 | Give a Video a full https url and w-full width; protocol-less urls load nothing and the seeded 540px width overflows | `give-video-full-https-url` |
| P1 | Replace the seeded h-full on a mobile Camera or Scanner inside a content-sized Stack with a custom height; it measures zero | `replace-seeded-h-full-mobile` |
| P1 | Don't ship an exportData button in a mobile app; the operation is silently dead there | `dont-ship-exportdata-button-mobile` |
| P1 | Return from a picker page with navigateBack and navigateToSpecificPage, resending every caller input with the result | `return-picker-page-navigateback-navigatetospecificpage` |
| P1 | Make the mobile defaultPageId a tab page; otherwise the app opens with no tab bar | `make-mobile-defaultpageid-tab-page` |
| P1 | Use the downloadFile action, not utils.downloadFile, on mobile; the helper does nothing there | `downloadfile-action-utils-downloadfile-mobile` |
| P1 | Give safe-area padding a numeric fallback on sign-in screens; deviceContext safeArea is missing there | `give-safe-area-padding-numeric` |
| P1 | Run the location action before binding deviceContext location coordinates; nothing reads a position on its own | `run-location-action-before-binding` |

## NAV (12)

| Sev | Rule | Id |
|---|---|---|
| P0 | Set navigationBar.navigatorType on a mobile app; unset with no navigator module, every tab page renders blank | `set-navigationbar-navigatortype-mobile-app` |
| P1 | Provide a reachable Log out in every app with sign-in, in Profile or More | `provide-reachable-log-out-app` |
| P1 | In a hand-built tab bar, navigate with replace and a run condition on the selected tab; each tap must not push a page | `hand-built-tab-bar-navigate` |
| P1 | Declare every page input a mobile page reads, with its type; an undeclared input arrives as text | `declare-page-input-mobile-page` |
| P1 | Never navigateToPage to a bottom-tab page from a pushed page; the phone lands on the first tab. Use navigateBack | `never-navigatetopage-bottom-tab-page` |
| P1 | Never open an adaptive_sheet from a page already open as a sheet; the phone silently does nothing | `never-open-adaptive-sheet-page` |
| P1 | Return a result with navigateBack: navigateToSpecificPage, pageId and every original pageInput, read in onPageFocus | `return-result-navigateback-navigatetospecificpage-pageid` |
| P1 | Keep defaultPageId on a top-level tab or drawer item; a default page outside them opens with no tab bar | `keep-defaultpageid-top-level-tab` |
| P1 | Keep navigation.primary empty on a stack-only mobile app; items under navigator None make navigation to them do nothing | `keep-navigation-primary-empty-stack` |
| P1 | In a navigator module read the active screen from pageInputs['activeTab'] (a slug), never activeItem or a page id | `navigator-module-read-active-screen` |
| P1 | Give a floating tab bar's module root position absolute, with no overflow scroll token or background image; either breaks the float | `give-floating-tab-bars-module` |
| P1 | Give a full_screen_modal page its own close or continue button; iOS cannot swipe it away | `give-full-screen-modal-page` |

## SEC (5)

| Sev | Rule | Id |
|---|---|---|
| P0 | Renew certificate-pinning public-key hashes before their expiry date; an expired pin breaks every request | `renew-certificate-pinning-public-key` |
| P0 | Never key data or permissions on deviceInfo.deviceId or isRooted; they identify a handset, not a person, and protect nothing | `never-key-data-permissions-deviceinfo` |
| P1 | Make Log Out clear every locally stored user key and unregister the push token, then land on sign-in; the next user sees nothing | `make-log-out-clear-locally` |
| P1 | Handle an expired or revoked session app-wide: clear it, open sign-in with a clear message and return the user to the page they were on | `handle-expired-revoked-session-app` |
| P1 | Never write ID document images or personal data to local storage; keep only a server file id | `never-write-id-document-images` |

## PERF (4)

| Sev | Rule | Id |
|---|---|---|
| P1 | Keep block inputs plain references: no functions, array methods or `{{ }}` over 200 characters | `keep-block-inputs-plain-references` |
| P1 | Keep on-load data sources below 2 (blocking at 5+); merge sources hitting the same automation | `keep-load-data-sources-below` |
| P1 | Serve static images as WebP at 1×-2× the box, under 200 KB, with width and height set | `serve-static-images-webp-1` |
| P1 | Past 160 blocks, defer below-the-fold heavy regions behind a 150-300 ms `onPageLoad` variable or Tabs | `past-160-blocks-defer-below` |

## DATA (3)

| Sev | Rule | Id |
|---|---|---|
| P1 | Trigger one network refresh per interaction: one `setPageVariable` `MERGE`, no extra `controlDataSource` | `trigger-one-network-refresh-interaction` |
| P1 | Fetch unchanging data once: no per-tap automation for local compute, no needless refetch, cache lookups | `fetch-unchanging-data-once-tap` |
| P1 | Refetch a page's main source on page focus when its data changes on another page, skipping the first open; native keeps old pages mounted | `refetch-pages-main-source-page` |

## STATE (3)

| Sev | Rule | Id |
|---|---|---|
| P1 | Gate every data region with a `CONTENT` Loader shown when neither `data` nor `error` exists; render chrome immediately | `gate-data-region-content-loader` |
| P1 | Bind `appearance.loading` on source and submit buttons, and add `showNotification` on success and error of writes | `bind-appearance-loading-source-submit` |
| P1 | Give every data region an empty state tested by length and an error state on `['error']` | `give-data-region-empty-state` |

## COMP (2)

| Sev | Rule | Id |
|---|---|---|
| P1 | Use 'sm' size for Copilot on mobile overrides | `sm-size-copilot-mobile-overrides` |
| P1 | Bind Export data to a real data source on native; the inline-array export does not work there | `bind-export-data-real-data` |

## LAYOUT (1)

| Sev | Rule | Id |
|---|---|---|
| P1 | Set width and height on bound Images, `CONTENT` Loaders and progress blocks before data lands | `set-width-height-bound-images` |

## THEME (1)

| Sev | Rule | Id |
|---|---|---|
| P1 | Store the theme font as one bare family name and pick only weights it ships; native matches by exact name, else draws the system font | `store-theme-font-one-bare` |
