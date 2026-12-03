# App rules: appendix (web and both)

The P0 and P1 rules of the `app-best-practices` rulebook (Headless plugin 3.76.5), generated from its `rules.json`
(regenerate with `tools/gen_appendix.py`). P0 blocks release (a broken or dead control, lost or leaked data, a page that
does not render); P1 is fixed before release. The rulebook's `references/<area>.md` explains each rule and its fix.
With UnifyApps Headless, `/ua:app-config-review` checks these; other AIs use this list as their checklist.


## SEC (92)

| Sev | Rule | Id |
|---|---|---|
| P0 | Client id and secret encrypted in the IdP config, never inline | `client-id-secret-encrypted-idp` |
| P0 | Never hold a password, card number or CVV in a page variable, event payload or navigation parameter | `never-hold-password-card-number` |
| P0 | Remove hidden developer shortcuts such as a long-press or tap sequence that signs in or opens a test screen before release | `remove-hidden-developer-shortcuts-such` |
| P0 | Lockout, rate limit and code checks run on the server; a client counter or page variable is not a security control | `lockout-rate-limit-code-checks` |
| P0 | Do not store passwords, hashes or card tokens in an app object or write them to logs; sign in through the IdP | `store-passwords-hashes-card-tokens` |
| P0 | Grant the app's roles VIEW on every standard entity type its sources read; entityTypeEnablement ALL does not cover standard types | `grant-apps-roles-view-standard` |
| P0 | Never ship a fixed or demo verification code or a mock 200 standing in for the real check | `never-ship-fixed-demo-verification` |
| P0 | Never pass a user id from the page to an automation or source that reads or writes user-owned records; take the user from the session | `never-pass-user-id-page` |
| P0 | No API keys, tokens or secrets in head code, footer code or custom HTML attributes | `api-keys-tokens-secrets-head` |
| P0 | Never take who the user is from a page input (userId, employeeId) and pass it on; any page or agent can open it as anyone | `never-take-user-page-input` |
| P0 | No key, token or password-shaped value in a page variable, constant, function or custom code | `key-token-password-shaped-value` |
| P0 | No object the app reads has skipPermissionsFilter: true or external: true unless the request asked for it | `object-app-reads-has-skippermissionsfilter` |
| P0 | Never bind data into an on* attribute, href, src or style in htmlAttributes; only data-* attributes take data | `never-bind-data-attribute-href` |
| P0 | No eval, innerHTML or document.write with data in page or app header and footer code | `eval-innerhtml-document-write-data` |
| P0 | Never bind user-typed text or an AI agent's answer unstripped into a Table HTML column, rich text or HTML Typography | `never-bind-user-typed-text` |
| P0 | Never bind a whole form or input object as a write parameter; send named fields only, never owner, status, amount or role | `never-bind-whole-form-input` |
| P0 | Never build an update or delete filter from page input alone; whoever sets the filter sets how many rows it hits | `never-build-update-delete-filter` |
| P0 | Never rely on a page data source filter to hide other users' records; use the permission filter or an owner-checked callable | `never-rely-page-data-source` |
| P0 | Never send a price, total, fee, discount or eligibility date from the page as a fact; the server works it out | `never-send-price-total-fee` |
| P0 | No page, source or agent input names who a message goes to; the automation reads the recipient from the record | `page-source-agent-input-names` |
| P0 | Grant the users, teams or roles record types only to an admin role; a holder could widen their own access | `grant-users-teams-roles-record` |
| P0 | Make every CSP row a host-shaped URL, 'self' or a bare scheme like data:; a pasted sentence there 500s every request of the app | `make-csp-row-host-shaped` |
| P0 | Put block.permissions at the block root beside component; written under component or content it gates nothing | `put-block-permissions-block-root` |
| P0 | Restrict a file with fileVisibility, not allowDownload false; hiding the button leaves the URL working | `restrict-file-filevisibility-allowdownload-false` |
| P0 | Verify the storage provider supports ONLY_ME or PUBLIC fileVisibility; otherwise files silently fall back to restricted | `verify-storage-provider-supports-me` |
| P0 | Set fileVisibility explicitly on every FileUpload and upload action; the app default visibility seeds only the builder panel | `set-filevisibility-explicitly-fileupload-upload` |
| P0 | Don't wire controlUser checkAuth or signInWithSSO on web; both are stubs that authenticate nobody and report success | `dont-wire-controluser-checkauth-signinwithsso` |
| P0 | Never put private values in setUrlParameters pageInputs; they land in the address bar, shared links and history | `never-put-private-values-seturlparameters` |
| P0 | Give a POPOVER share an anchorBlockId, or use MODAL with GENERAL_ACCESS; otherwise role restrictions are silently dropped | `give-popover-share-anchorblockid-modal` |
| P0 | Declare a public page's variables, functions and constants on that page; it can't read the global page's app variables | `declare-public-pages-variables-functions` |
| P0 | Restrict a block's data with the data source's advancedOptions.permissions too; block permissions only hide the view | `restrict-blocks-data-data-sources` |
| P0 | Check every permission group id and name resolves; an unknown one locks everyone out silently | `check-permission-group-id-name` |
| P0 | Set page permissions through the app record (page settings), never the page's own permissions key, which gates nothing | `set-page-permissions-through-app` |
| P0 | Make a page private by removing it from both app-record public lists; clearing one flag leaves it public | `make-page-private-removing-both` |
| P0 | Never let a page input decide access; it is part of the URL a visitor can retype | `never-let-page-input-decide` |
| P0 | Never gate what a user may see or do on userContext roles in a binding; use interface and data source permissions | `never-gate-what-user-may` |
| P0 | Don't embed a private module in a public page or public app; make the module public or move the content | `dont-embed-private-module-public` |
| P0 | On a PUBLIC app with public uploads allowed, treat every upload as public; don't collect sensitive files there | `public-app-public-uploads-allowed` |
| P0 | Never put utils.getAuthToken output into displayed text, a link or a query string; it leaks the credential | `never-put-utils-getauthtoken-output` |
| P1 | Avoid using logged-in user pills in data sources | `avoid-logged-user-pills-data` |
| P1 | Avoid Using HTML Type in Typography Block | `avoid-html-type-typography-block` |
| P1 | Don't make the app public unless it must be | `dont-make-app-public-unless` |
| P1 | Define a Content Security Policy | `define-content-security-policy` |
| P1 | Promptguard on any publicly embedded agent | `promptguard-publicly-embedded-agent` |
| P1 | enforce.validate.redirect.url is TRUE, so there is no open redirect | `enforce-validate-redirect-url-true` |
| P1 | No inline <script> in the custom code header or footer | `inline-script-custom-code-header` |
| P1 | A public page's sources read deployed entities; a module's sources need its own publicAccess | `public-pages-sources-read-deployed` |
| P1 | No permission group that nobody holds; it locks everyone out | `permission-group-nobody-holds-locks` |
| P1 | Rate-limit queries per user on public surfaces | `rate-limit-queries-user-public` |
| P1 | Mask PII in uploaded documents; keep chat and email bodies out of observability when the client asks | `mask-pii-uploaded-documents-keep` |
| P1 | Page permissions gate nothing on their own; check the publicity lists and groups | `page-permissions-gate-nothing-own` |
| P1 | Every module inside a private app has publicAccess off unless a public page uses it | `module-inside-private-app-has` |
| P1 | Do not set forceCSPHeaders on the app record; it replaces whole directives (img-src, media-src, script-src) and beats Resource Control rows | `set-forcecspheaders-app-record-replaces` |
| P1 | List every third-party host the app loads (maps, Teams SDK, captcha, CDN fonts) in CSP Resource Control; check the console after publish | `list-third-party-host-app` |
| P1 | Restrict a browser-exposed map API key by HTTP referrer, API list and daily quota in the provider console | `restrict-browser-exposed-map-api` |
| P1 | Give the default All users role view permission on apps and pages; an empty role leaves members seeing only apps they created | `give-default-users-role-view` |
| P1 | Review pages and apps switched to public in a change set; AI agent tools can make them public with only edit permission | `review-pages-apps-switched-public` |
| P1 | Actions that write a user's data check sign-in and role first; guests and co-tenants must not reach them by tapping | `actions-write-users-data-check` |
| P1 | Serve receipts and private documents through expiring signed links, never permanent public URLs | `serve-receipts-private-documents-through` |
| P1 | Give an app that has a Login template page a separate home page; login returns to / and reopens the login form otherwise | `give-app-has-login-template` |
| P1 | An embedded app lists the parent origin in its frame-ancestors; a login token in the parent page's URL is never accepted by the child | `embedded-app-lists-parent-origin` |
| P1 | SSO inside an iframe signs in through a popup, and the identity provider's partitioned-cookie setting matches the deployed build | `sso-inside-iframe-signs-through` |
| P1 | List only named hosts in the CSP allowed sources; no "*" or bare "https:" | `list-named-hosts-csp-allowed` |
| P1 | Fill "Who can embed this app" only with the client's own domains, and leave it empty when nothing embeds the app | `fill-embed-app-clients-own` |
| P1 | Add every third-party host the app loads (head code, iframes, image and font URLs) to CSP allowed sources, or it breaks once CSP is on | `add-third-party-host-app` |
| P1 | Set initial file visibility to private when users upload personal or business documents | `set-initial-file-visibility-private` |
| P1 | Give each upload block or action a visibility that matches what it accepts; its own setting overrides the app default | `give-upload-block-action-visibility` |
| P1 | Never upload sensitive images or documents as builder assets; property-panel uploads are always public | `never-upload-sensitive-images-documents` |
| P1 | Read the signed-in user from userContext; never a hard-coded name, id, initials or a persona picker in place of sign-in | `read-signed-user-usercontext-never` |
| P1 | Never build an in-app persona or role switcher; give each persona a real login with a real role | `never-build-app-persona-role` |
| P1 | Use PUBLIC file access only for images and files the app displays; private documents get USER or APPLICATION scope | `public-file-access-images-files` |
| P1 | Use anonymous user identification in Microsoft Clarity unless the client approved named tracking | `anonymous-user-identification-microsoft-clarity` |
| P1 | Keep impersonation, delegation and hierarchy impersonation off unless the client asked for them | `keep-impersonation-delegation-hierarchy-impersonation` |
| P1 | Point UAE Pass at env production in a production app, never staging | `point-uae-pass-env-production` |
| P1 | List only the client's own origins in allowedOrigins; never a wildcard | `list-clients-own-origins-allowedorigins` |
| P1 | Check any URL a page opens, loads or navigates to that comes from a record or user input against an allowlist | `check-url-page-opens-loads` |
| P1 | Set allowed types, size and count on every file upload; allow a named list, never svg or html unless the job needs it | `set-allowed-types-size-count` |
| P1 | Prefix ' to export cells starting with =, +, - or @ so a spreadsheet can't run them as formulas | `prefix-export-cells-starting-spreadsheet` |
| P1 | Give every Storage fetch a fields list of what the page shows; without one every field reaches the browser | `give-storage-fetch-fields-list` |
| P1 | Answer not found and not yours with the same message, so record ids can't be probed | `answer-found-yours-same-message` |
| P1 | Never show a raw source error (stack trace, SQL, connector error, host name) to the user; show one plain sentence | `never-show-raw-source-error` |
| P1 | Never put typed text, search terms or form values in a usage-tracking event; only event codes and control names | `never-put-typed-text-search` |
| P1 | Keep properties.flags.allowReadWriteExpressions off; it lets every {{ }} binding reach the real document, cookies and storage | `keep-properties-flags-allowreadwriteexpressions-off` |
| P1 | Turn on properties.flags.shouldReEvaluateUsingEntityIds so {{ }} text arriving in page inputs or records is shown, never run | `turn-properties-flags-shouldreevaluateusingentityids-text` |
| P1 | Treat a Comments delete add-on as visible on every comment; enforce who may delete on the server | `treat-comments-delete-add-visible` |
| P1 | Make a PDFViewer customDownloadUrl point at the document shown; it silently replaces what Download saves | `make-pdfviewer-customdownloadurl-point-document` |
| P1 | Omit allowedRoleIds to allow every role; keep defaultRoleId inside the allowed list when restricting | `omit-allowedroleids-allow-role-keep` |
| P1 | Remember permission groups in one map are ANDed; listing two groups to mean either locks out most users | `remember-permission-groups-one-map` |
| P1 | Grant a new permission group to a Role and a RoleMapping before gating blocks on it | `grant-new-permission-group-role` |
| P1 | Create login, signup, MFA, forgot and update password pages from the auth templates, not plain pages at those slugs | `create-login-signup-mfa-forgot` |
| P1 | Keep environment variables off the path that decides what a public page shows; they are not loaded there | `keep-environment-variables-off-path` |
| P1 | Never upload sensitive files through property panels (Image, PDF, brand); builder assets are stored PUBLIC | `never-upload-sensitive-files-through` |

## COMP (78)

| Sev | Rule | Id |
|---|---|---|
| P0 | Never mark a document verified, a payment paid or a request sent from a timer or a click; wait for the server answer | `never-mark-document-verified-payment` |
| P0 | With Camera face detection on, keep detectFace true; detectFace false with orientation set removes the shutter button | `camera-face-detection-keep-detectface` |
| P0 | Give a CommentInput a sendMessage action wired to onAddComment; the seeded empty actions list leaves no way to send | `give-commentinput-sendmessage-action-wired` |
| P0 | Set a Comments block's assetId; without it reads work and every post, reply and delete silently does nothing | `set-comments-blocks-assetid-without` |
| P0 | Set aiAgentId on every Copilot and CopilotVoice; without it the block renders nothing at all | `set-aiagentid-copilot-copilotvoice-without` |
| P0 | Use only catalogue tokens in supportedFileTypes (text/plain, image/jpg); one unknown like .txt hides the whole block | `catalogue-tokens-supportedfiletypes-text-plain` |
| P0 | Write a Link's openInNewTab as {value:true}; a bare boolean takes the whole block down | `write-links-openinnewtab-value-true` |
| P0 | Write Slider and AxisIconPicker editable flags as {value:bool}; a bare true throws and takes the page down | `write-slider-axisiconpicker-editable-flags` |
| P0 | Keep a Table's columns key, even as []; a missing columns key makes the block throw | `keep-tables-columns-key-even` |
| P1 | Define a primary key for tables | `define-primary-key-tables` |
| P1 | Define a primary key for repeatables | `define-primary-key-repeatables` |
| P1 | Enable message send Action for Copilot inputs | `enable-message-send-action-copilot` |
| P1 | Reimplement Icon with Card, Pressable or IconButton | `reimplement-icon-card-pressable-iconbutton` |
| P1 | Ensure card components contain header and footer | `ensure-card-components-contain-header` |
| P1 | Pressable must include interactions, otherwise use Stack | `pressable-include-interactions-otherwise-stack` |
| P1 | Tables should have pagination enabled | `tables-have-pagination-enabled` |
| P1 | Use Dynamic Pagination Total for Repeatables | `dynamic-pagination-total-repeatables` |
| P1 | Pagination State Not Wired to Data Source | `pagination-state-wired-data-source` |
| P1 | Use an Image block for external images or graphics | `image-block-external-images-graphics` |
| P1 | Rebuild identical hand-built sibling subtrees as one Repeatable, using literal `content.data` and `content.primaryKey` | `rebuild-identical-hand-built-sibling` |
| P1 | Chain actions after a form only on Submit form; Validate form always resolves, so a chained action runs even with empty required fields | `chain-actions-after-form-submit` |
| P1 | Every input that feeds a form's validity function re-runs it on change, so the last field picked can still enable submit | `input-feeds-forms-validity-function` |
| P1 | No control or screen behind navigation shows Coming soon in a released app; build the flow or remove the entry point | `control-screen-behind-navigation-shows` |
| P1 | Give every Drawer and Modal an action that opens it and one that closes it; it starts closed and no key opens it | `give-drawer-modal-action-opens` |
| P1 | Give every Pressable, Button, IconButton, Link or Chip outside a Form an event | `give-pressable-button-iconbutton-link` |
| P1 | Read a CodeEditor's typed text from b_<id>['value'], never content.payload, which is only the seed | `read-codeeditors-typed-text-b` |
| P1 | Never pair a Button's type submit and formBlockId with a hand-wired submitForm onClick; one click submits the form twice | `never-pair-buttons-type-submit` |
| P1 | Hang post-submit actions on the Form's onSubmit event; an onSubmit stored on a Button never fires | `hang-post-submit-actions-forms` |
| P1 | Set a Button's type submit or reset together with formBlockId; either half alone does nothing | `set-buttons-type-submit-reset` |
| P1 | Give an Avatar's content.data a type (image or icon) and always a fallbackText name; without it mobile renders no avatar | `give-avatars-content-data-type` |
| P1 | Bind an AvatarGroup's rows at content.mappedAvatars.data and give its accessors field names, never {{ }} expressions | `bind-avatargroups-rows-content-mappedavatars` |
| P1 | Set a ButtonGroup's content.type to default or toggle explicitly; absent or misspelled renders a single dropdown | `set-buttongroups-content-type-default` |
| P1 | Use a web Calendar view name that exists on web; timeGridTwoDay renders nothing there | `web-calendar-view-name-exists` |
| P1 | Write a Camera recording duration in milliseconds; 10 stops the clip almost at once | `write-camera-recording-duration-milliseconds` |
| P1 | Replace a new Carousel's five seeded example slides and delete their subtrees; don't append real slides after them | `replace-new-carousels-five-seeded` |
| P1 | Give a DYNAMIC Carousel a row template block, or it renders nothing | `give-dynamic-carousel-row-template` |
| P1 | On a DYNAMIC Cascader fill mappedOptions.mapping.value; without it no tree is built at all | `dynamic-cascader-fill-mappedoptions-mapping` |
| P1 | After repointing a Chart's data, map xAxisValue, groupBy and every series to fields the new source returns | `after-repointing-charts-data-map` |
| P1 | Fill every Chart series value with a real column; the builder's placeholder series2 resolves to nothing | `fill-chart-series-value-real` |
| P1 | Store a Chart's chartType only through the whole-component transform; a lone chartType write leaves it unrenderable | `store-charts-charttype-through-whole` |
| P1 | Map id and createdTime in a CommentList's mappedMessageDetails, or every row is dropped and the empty state shows | `map-id-createdtime-commentlists-mappedmessagedetails` |
| P1 | Give a CommentList replyComment add-on an actions list and an inner id; without them the block or button vanishes | `give-commentlist-replycomment-add-actions` |
| P1 | Bind a Comments block's data to the data source expression itself, not a list of comment objects, or writes no-op | `bind-comments-blocks-data-data` |
| P1 | Open a ContextualDialog from an event (showContextualDialog); dialogBlockId only anchors it | `open-contextualdialog-event-showcontextualdialog-dialogblockid` |
| P1 | Point a CopilotVoiceTranscripts or CopilotVideo copilotId at a Copilot or CopilotVoice on the same page | `point-copilotvoicetranscripts-copilotvideo-copilotid-copilot` |
| P1 | Give a Copilot and its CopilotHistory the same chatSource spelled identically, or the history stays empty | `give-copilot-copilothistory-same-chatsource` |
| P1 | Set a Drawer's variant explicitly; absent renders the page form, an empty panel without a pageId | `set-drawers-variant-explicitly-absent` |
| P1 | Store FileUpload maxFiles and maxFileSize as whole numbers; a string or decimal silently means no cap | `store-fileupload-maxfiles-maxfilesize-whole` |
| P1 | Store FileUpload restriction and access keys flat on content, never under fileRestrictions or accessOptions | `store-fileupload-restriction-access-keys` |
| P1 | List in allowedFilterFields every field a field filter control points at; others vanish in the published app | `list-allowedfilterfields-field-field-filter` |
| P1 | Give every options form field its real options; one created without them ships three sample options | `give-options-form-field-real` |
| P1 | Bind a dropdown field's foreignKeyReference dataSource to the list, not one record ([0]) | `bind-dropdown-fields-foreignkeyreference-datasource` |
| P1 | Store form field types as ids (STRING, BOOLEAN, FILE_UPLOADER, OTP), not the builder's labels | `store-form-field-types-ids` |
| P1 | Never leave an Image as type UPLOAD with missing or half uploadDetails; it renders empty space | `never-leave-image-type-upload` |
| P1 | Bind KeyValue mappedFields.data to an array of rows and give each mapped field a type, or the block renders empty | `bind-keyvalue-mappedfields-data-array` |
| P1 | Keep KeyValue appearance.size set; the first mapped field added without it throws | `keep-keyvalue-appearance-size-set` |
| P1 | Set a hand-written Menu's type to exactly STATIC; anything else picks DYNAMIC and renders nothing without menuItem.value | `set-hand-written-menus-type` |
| P1 | Wire MessageInput and CopilotInput events with a targetId that matches an action id; untargeted events never fire | `wire-messageinput-copilotinput-events-targetid` |
| P1 | Point an OrganizationChart's primaryKey at a unique field; duplicates silently drop every later record | `point-organizationcharts-primarykey-unique-field` |
| P1 | Give a PAGE-paged Repeatable an addOns.page.total, or the footer renders nothing | `give-page-paged-repeatable-addons` |
| P1 | Point a Repeatable primaryKey at a field the row has; a missing field falls back to positions | `point-repeatable-primarykey-field-row` |
| P1 | Give single-select options flat label and value keys, not name, text or id | `give-single-select-options-flat` |
| P1 | Bind a StepIndicator's content.source to the stepper's currentStep; absent shows every step pending | `bind-stepindicators-content-source-steppers` |
| P1 | Point a Stepper's defaultStepValue at a visible step's value; a label or hidden step leaves nothing active | `point-steppers-defaultstepvalue-visible-steps` |
| P1 | Fill mapping keys (stepMappings, mappedTab, menuItem, options.label) with field names, never display text | `fill-mapping-keys-stepmappings-mappedtab` |
| P1 | Wire an onClick event to every Table row action id; a row action carries no behaviour of its own | `wire-onclick-event-table-row` |
| P1 | Set a Table's gridLineAxis when row selection is on; absent breaks the selection column | `set-tables-gridlineaxis-row-selection` |
| P1 | Add Table bulk actions only with MULTIPLE row selection; SINGLE or NONE never shows the bulk bar | `add-table-bulk-actions-multiple` |
| P1 | Fill every Tab's panel; a tab left on __PLACEHOLDER__ shows a blank panel | `fill-tabs-panel-tab-left` |
| P1 | Write every Timer value in milliseconds and the mode as a bare string, re-setting start and end when switching mode | `write-timer-value-milliseconds-mode` |
| P1 | Write controlMediaUploads maxFileSize in megabytes; a byte count means no limit | `write-controlmediauploads-maxfilesize-megabytes-byte` |
| P1 | Don't use pickFromGallery on web; it throws there, use uploadFiles | `dont-pickfromgallery-web-throws-uploadfiles` |
| P1 | Include an image type in supportedFileTypes on capturePhoto, or every captured photo is rejected | `include-image-type-supportedfiletypes-capturephoto` |
| P1 | Give exportData a literal fileName without extension, a fileType, and a sheetName under 31 chars with no slash | `give-exportdata-literal-filename-without` |
| P1 | Match copilot and platform automation properties_type to the seeded record byte for byte, case included | `match-copilot-platform-automation-properties` |
| P1 | Give every CURRENCY value a currencyCode; without it the amount renders with no symbol | `give-currency-value-currencycode-without` |
| P1 | Don't use BottomSheet or controlBottomSheet on web; a bottom Drawer is a side drawer on desktop | `dont-bottomsheet-controlbottomsheet-web-bottom` |
| P1 | Give a Calendar in events mode events.data plus id, start and end mapping paths, or no events draw | `give-calendar-events-mode-events` |

## INT (77)

| Sev | Rule | Id |
|---|---|---|
| P0 | Remove duplicate page slugs and duplicate sibling segments | `remove-duplicate-page-slugs-duplicate` |
| P0 | Set both moduleId and moduleInterfaceRecordId on a Module embed; moduleId alone does not load | `set-both-moduleid-moduleinterfacerecordid-module` |
| P0 | Set both templateComponentId and templateInterfaceRecordId on a TemplateComponent, copied from one options row | `set-both-templatecomponentid-templateinterfacerecordid-templatecomponent` |
| P0 | Point submitForm formId at an existing Form block; a stale id runs onSuccessActions over a form that never submitted | `point-submitform-formid-existing-form` |
| P0 | Never store both content.blockId and content.blockIds on one block; the next save deletes every child in the list | `never-store-both-content-blockid` |
| P0 | Use only slot keys the block declares; an invented slot key's subtree is deleted on the next save or builder open | `slot-keys-block-declares-invented` |
| P0 | Point page layout.body, header and footer at existing blocks (root_id, header_id, footer_id); a missing body id renders blank | `point-page-layout-body-header` |
| P0 | Store block visibility only at block.visibility; a condition under component or appearance is ignored and the block always shows | `store-block-visibility-block-visibility` |
| P1 | Delete unused page variable from the page for better performance | `delete-unused-page-variable-page` |
| P1 | Delete unused page function from the page for better performance | `delete-unused-page-function-page` |
| P1 | Delete unused page data source from the page for better performance | `delete-unused-page-data-source` |
| P1 | Delete unused page blocks (check switched off in the builder) | `delete-unused-page-blocks-check` |
| P1 | Remove deprecated CodeEditor content binding | `remove-deprecated-codeeditor-content-binding` |
| P1 | Give blocks, variables and functions on a page unique names | `give-blocks-variables-functions-page` |
| P1 | No dangling references in the dependency graph | `dangling-references-dependency-graph` |
| P1 | Place every page the tree reports with a null address | `place-page-tree-reports-null` |
| P1 | Reconcile any `parentId` that disagrees with the parent's `children` array | `reconcile-parentid-disagrees-parents-children` |
| P1 | Attach segments the root can't reach, and pages holding a slug no segment holds | `attach-segments-root-cant-reach` |
| P1 | Check config arrays like a Carousel's `items[].blockId` before calling an outline `unreferenced` block an orphan | `check-config-arrays-like-carousels` |
| P1 | Switch `header_id` / `footer_id` visibility on after filling them | `switch-header-id-footer-id` |
| P1 | Replace deprecated block types | `replace-deprecated-block-types` |
| P1 | Every cross-reference id resolves: navigation, action payloads, parentId, slots, dpOn paths | `cross-reference-id-resolves-navigation` |
| P1 | Data source references resolve by id or by name | `data-source-references-resolve-id` |
| P1 | Every block is reachable from body, header or footer | `block-reachable-body-header-footer` |
| P1 | No cycles in parentId chains | `cycles-parentid-chains` |
| P1 | Every data source dpOn names blocks that still exist | `data-source-dpon-names-blocks` |
| P1 | Treat `Handler with ID … already registered` as module double-mount noise until config shows a real duplicate | `treat-handler-id-already-registered` |
| P1 | Keep the platform prefix on block ids; an id like startWithEntityDataTable drops out of dependencies, so its source never refetches | `keep-platform-prefix-block-ids` |
| P1 | A Module block nested in another module names the module's interface (moduleInterfaceRecordId or moduleId$$interfaceId), not a bare id | `module-block-nested-another-module` |
| P1 | No block lists the same child id twice in content.blockIds | `block-lists-same-child-id` |
| P1 | A saved dependency list (dP, dpOn) never names the block itself or a runtime-only path such as currentData[1].role | `saved-dependency-list-dp-dpon` |
| P1 | After cloning an app, check its custom login, signup, MFA and password pages use the clone's ids and the clone has a domain mapping | `after-cloning-app-check-custom` |
| P1 | No image, icon or font URL points at another tenant, environment or localhost; host every asset on the app's own tenant | `image-icon-font-url-points` |
| P1 | A module embedded from another app runs that app's deployed version; publish it before the host or the host shows old behaviour | `module-embedded-another-app-runs` |
| P1 | Every embedded module id resolves to a live, published module; a deleted module fails with a 500 on each page load | `embedded-module-id-resolves-live` |
| P1 | Host every image on the app's own tenant: no other-environment links and no data: image values in blocks or variables | `host-image-apps-own-tenant` |
| P1 | Get every page and every automation it calls above a Best Practice score of 90 before review; treat 90 as a floor | `get-page-automation-calls-above` |
| P1 | Place no visible blocks on the global page; its blocks render nowhere | `place-visible-blocks-global-page` |
| P1 | A public page never reads global-page variables or functions; they read as nothing there. Keep its constants on the page | `public-page-never-reads-global` |
| P1 | Never put a header, menu or banner block on the global page; it is stored and never drawn | `never-put-header-menu-banner` |
| P1 | Copy every enum and token value exactly as its sheet gives it; an unknown value is silently ignored | `copy-enum-token-value-exactly` |
| P1 | Remove duplicate rows from CSP lists, app variants and Pusher channels or events; a duplicate Pusher event runs its actions twice | `remove-duplicate-rows-csp-lists` |
| P1 | Compare a Stepper's activeStepId or a Tabs' activeTab only to a value its own steps or tabs list; any other never or always fires | `compare-steppers-activestepid-tabs-activetab` |
| P1 | Keep the same child list under every block on every device; per-device overrides change props, not the tree | `keep-same-child-list-under` |
| P1 | Store closed-set keys (variant, type, mode) as one of the values the block's sheet lists; others store and render wrong silently | `store-closed-set-keys-variant` |
| P1 | Pass a Drawer, Modal or ContextualDialog only the inputs its target page declares; other names are silent no-ops | `pass-drawer-modal-contextualdialog-inputs` |
| P1 | Keep action and option ids stable when editing in place; every event pointing at the old id stops firing | `keep-action-option-ids-stable` |
| P1 | Keep every Form field present in schema, layout and ui:order together; a field in only one half half-exists | `keep-form-field-present-schema` |
| P1 | After renaming a form field key, update every binding that named the old key; nothing follows the rename | `after-renaming-form-field-key` |
| P1 | After turning on multipleFiles, index every binding to that field ([0]); single-file paths stop resolving | `after-turning-multiplefiles-index-binding` |
| P1 | After switching a slider or date field to range, update bindings; the value becomes an object | `after-switching-slider-date-field` |
| P1 | Remove a stored appearance.disabled: true the panel can't show unless the button is meant to be dead | `remove-stored-appearance-disabled-true` |
| P1 | After repointing a Modal, Drawer or Module at another page, rewrite its inputs for the new target | `after-repointing-modal-drawer-module` |
| P1 | After repointing a TemplateComponent, rewrite its inputs, overrides, slots and inbound event ids | `after-repointing-templatecomponent-rewrite-inputs` |
| P1 | Spell event types exactly as the block declares them (onClick, not OnClick or on_click) | `spell-event-types-exactly-block` |
| P1 | Write controlModal, controlDrawer and controlMediaUploads operation explicitly; the builder default is not stored | `write-controlmodal-controldrawer-controlmediauploads-operation` |
| P1 | Point controlDrawer at a Drawer on the same page as the trigger, and controlModal at a real Modal block | `point-controldrawer-drawer-same-page` |
| P1 | Use operation values like setLanguage or logout inside controlUser, never as the actionType | `operation-values-like-setlanguage-logout` |
| P1 | Write variableId and functionId as literal ids; a {{ }} there never resolves and the action dies silently | `write-variableid-functionid-literal-ids` |
| P1 | Reference entities in bindings by id (var_x, func_x, e_x, b_x), never by display name; a name fails silently | `reference-entities-bindings-id-var` |
| P1 | Read a module's output off the Module block id and its inputs inside as pageInputs; wire each outbound event by eventType | `read-modules-output-off-module` |
| P1 | Embed another app's module with moduleId <moduleId>$$<interfaceId> | `embed-another-apps-module-moduleid` |
| P1 | Send a TemplateComponent or Module inbound event only by a name it declares; a missing inboundEvent fails silently | `send-templatecomponent-module-inbound-event` |
| P1 | Omit targetId on block-level handlers and copy column and field target ids from the block; a miss never falls back | `omit-targetid-block-level-handlers` |
| P1 | Keep a Repeatable's row template out of every parent child list, or it renders twice | `keep-repeatables-row-template-out` |
| P1 | Build page content inside root_id; a second root Stack is never rendered | `build-page-content-inside-root` |
| P1 | Keep event definitions in page.events and handlers in interactions.events; the wrong shape in either is dead | `keep-event-definitions-page-events` |
| P1 | Give every declared page output a matching entry in output; a declaration alone publishes nothing | `give-declared-page-output-matching` |
| P1 | After renaming a page input, update every link, embedding block and binding; nothing follows the old name | `after-renaming-page-input-update` |
| P1 | Don't set isTemplate on a working app page; it hides the page from the app while still routing to it | `dont-set-istemplate-working-app` |
| P1 | Point integrations.copilotChat.interfaceId at a separate COPILOT app, never the current app | `point-integrations-copilotchat-interfaceid-separate` |
| P1 | Never store visibility or enabled as {value:'conditions'} without a conditions payload | `never-store-visibility-enabled-value` |
| P1 | Never bind a data source's previewResult; it is filled only by builder preview runs and empty in the app | `never-bind-data-sources-previewresult` |
| P1 | Give page-input reads a fallback unless the inputSchema layout carries ua:valueSemanticsVersion 2; defaults skip published apps | `give-page-input-reads-fallback` |
| P1 | Read inputs inside a module or template component from pageInputs; pageParams of the host are never passed in | `read-inputs-inside-module-template` |
| P1 | Don't call controlBlockMethod from a host on a block inside a module; drive it through module inputs and events | `dont-call-controlblockmethod-host-block` |
| P1 | Fill every key a block's chosen mode requires (mapped mode its mapping, page variant its pageId, snapPoints mode its points) | `fill-key-blocks-chosen-mode` |

## DATA (76)

| Sev | Rule | Id |
|---|---|---|
| P0 | Delete and update mutations are constrained by a record id or filter | `delete-update-mutations-constrained-record` |
| P0 | Callable data sources bind to a deployed automation; a saved but undeployed one fails at run time while the build looks fine | `callable-data-sources-bind-deployed` |
| P0 | Every data source calls a deployed callable whose inputs match its parameters by name and type | `data-source-calls-deployed-callable` |
| P0 | Bind a FileUpload uploadFolderPath to a record, user or date; a constant path makes each upload replace the last | `bind-fileupload-uploadfolderpath-record-user` |
| P0 | Give an entity Form an action, or submit reports success and writes nothing | `give-entity-form-action-submit` |
| P0 | Don't wire your own save onto an entity Form's submit; it already saves the record, so a second write duplicates it | `dont-wire-your-own-save` |
| P0 | Keep a Form's initialFormData to field keys only; an extra key like a record id makes submit fail and onSubmit never runs | `keep-forms-initialformdata-field-keys` |
| P0 | Give a Table with editable columns an identifier; without it every edit is thrown away | `give-table-editable-columns-identifier` |
| P0 | Wire an onSave handler to a Table's saveAction add-on; without it inline edits are lost on reload | `wire-onsave-handler-tables-saveaction` |
| P0 | Write Razorpay amounts in the smallest unit (paise); 100 is one rupee | `write-razorpay-amounts-smallest-unit` |
| P0 | Send only uploaded files: filter mediaUploads on isUploaded before passing urls to a data source | `send-uploaded-files-filter-mediauploads` |
| P1 | Disable run on page load for automatic data sources | `disable-run-page-load-automatic` |
| P1 | Use manual data sources for nested tables | `manual-data-sources-nested-tables` |
| P1 | Don't trigger a data source right before a Go to Page action | `dont-trigger-data-source-right` |
| P1 | Run periodic queries no more often than every 5 seconds | `run-periodic-queries-more-often` |
| P1 | Use debounce, not delay, for onChange data source triggers | `debounce-delay-onchange-data-source` |
| P1 | Use `['context']['item']` inside rows and `['selectedItem']` in the Repeatable's own events | `context-item-inside-rows-selecteditem` |
| P1 | Point every Table column over a Storage source at `properties.<field>` in its `fieldKey` | `point-table-column-over-storage` |
| P1 | List fetches set paginateBy and a limit; MULTIPLE without a limit is unbounded | `list-fetches-set-paginateby-limit` |
| P1 | Dependent reads refetch after a create, update or delete | `dependent-reads-refetch-after-create` |
| P1 | refetchOnWindowFocus off for mutations and reference data | `refetchonwindowfocus-off-mutations-reference-data` |
| P1 | Each data source answers the question the screen asks | `data-source-answers-question-screen` |
| P1 | Aggregate at the source, not in a page function over thousands of rows | `aggregate-source-page-function-over` |
| P1 | A selection-driven refetch never re-downloads an unfiltered heavy source | `selection-driven-refetch-never-re` |
| P1 | A page never falls back to a hardcoded demo user, record or file when its input id is missing; show a not-found state | `page-never-falls-back-hardcoded` |
| P1 | Run filter, search, sort and counts in the source query; a client-side function over a capped page hides records | `run-filter-search-sort-counts` |
| P1 | A list source's limit and offset must be exactly the list's pagination pills; any wrapper expression turns paging into one fetch | `list-sources-limit-offset-exactly` |
| P1 | A variable copied from a page or module input is re-synced when the input changes; validation reads the live source, not the stale copy | `variable-copied-page-module-input` |
| P1 | Handle a mutation's outcome in its onSuccess and onFailure; sibling actions after the trigger run before the answer exists | `handle-mutations-outcome-onsuccess-onfailure` |
| P1 | Filter keyword fields with EQUAL or IN; CONTAINS on a keyword field in a storage fetch silently narrows to the viewer's own records | `filter-keyword-fields-equal-contains` |
| P1 | Inside a Table CUSTOM cell or Repeatable row, read a cell block's value from the row context or event, never b_<id>['value'] | `inside-table-custom-cell-repeatable` |
| P1 | A source that reads variables or blocks not set yet on load carries a disable condition until its inputs resolve | `source-reads-variables-blocks-set` |
| P1 | A list source has no silent 200-row default cap; set paginateBy, limit and a pager or rows past the cap vanish | `list-source-has-silent-200` |
| P1 | Keep holds, lockouts and expiry deadlines in a server-owned record; a page-variable timer restarts on reopen and blocks nobody | `keep-holds-lockouts-expiry-deadlines` |
| P1 | Filter page reads of tables that grow every day by date, with a default range when the user picks none | `filter-page-reads-tables-grow` |
| P1 | Resolve related names from one loaded list mapped by id; never one request per row | `resolve-related-names-one-loaded` |
| P1 | After a write, also refresh other sources the page derives from it, such as an audit trail or a count | `after-write-refresh-other-sources` |
| P1 | Write a file into a file-uploader field as the file descriptor object, never a bare URL string; a string stores {} | `write-file-file-uploader-field` |
| P1 | Never store a file as base64 in a record field; store the uploaded file's URL or descriptor | `never-store-file-base64-record` |
| P1 | Write the record only after the upload finishes; never save a preview blob: URL | `write-record-after-upload-finishes` |
| P1 | Filter rows in the data source, never by fetching everything and filtering in a page function | `filter-rows-data-source-never` |
| P1 | Check every label a state binding picks against the row's real values; state names that don't match the data show wrong labels | `check-label-state-binding-picks` |
| P1 | Put a callable's inputs under inputs.parameters; inputs left under callable_loader are stored but never read | `put-callables-inputs-under-inputs` |
| P1 | Turn refetchOnWindowFocus off on a source whose onSuccess sets page variables; each return to the tab resets that state | `turn-refetchonwindowfocus-off-source-whose` |
| P1 | Run a data source that calls a writing automation as manual, never automatic | `run-data-source-calls-writing` |
| P1 | Never bind a page variable in an app-scoped data source; an app-level binding reads only global variables | `never-bind-page-variable-app` |
| P1 | Filter a storage fetch only through inputs.triggerInputCondition in its documented shape; any other shape silently returns every row | `filter-storage-fetch-through-inputs` |
| P1 | Totals computed from fetched rows count only the fetched page (limit 20 by default); compute totals at the source | `totals-computed-fetched-rows-count` |
| P1 | Replace a layout's literal sample in content.data with a real binding before release; sample rows on screen prove nothing | `replace-layouts-literal-sample-content` |
| P1 | Navigate or show a success toast only in the write's onSuccess, never earlier in the same chain | `navigate-show-success-toast-writes` |
| P1 | Every bound path exists in its source's output schema | `bound-path-exists-sources-output` |
| P1 | A refresh timer triggers only its region's source, never every source or one whose onSuccess sets page variables | `refresh-timer-triggers-regions-source` |
| P1 | Leave no sample people, numbers or dates from the design where a source's data belongs | `leave-sample-people-numbers-dates` |
| P1 | Never bind an editable input's default or seed value to a source that refreshes; each refresh overwrites what the user typed | `never-bind-editable-inputs-default` |
| P1 | Bind a Filters block's value into each consuming source's filter input; listing sources in dataSourceIds filters nothing | `bind-filters-blocks-value-consuming` |
| P1 | Don't test an untouched form checkbox or toggle for false; it submits no key at all | `dont-test-untouched-form-checkbox` |
| P1 | Never give a form option the value 0 or empty string; it is replaced by the label | `never-give-form-option-value` |
| P1 | Give form options explicit value and label when anything matches on value; bare strings get camel-cased values | `give-form-options-explicit-value` |
| P1 | Give a phone field a default country when the code is hidden; the submitted dialCode is otherwise 91 for everyone | `give-phone-field-default-country` |
| P1 | Bind a Repeatable, TreeView or Table data to the record list, never the response envelope object | `bind-repeatable-treeview-table-data` |
| P1 | Keep an entity Table's inputs bindings; clearing them disconnects the toolbar filters from the server | `keep-entity-tables-inputs-bindings` |
| P1 | Use controlDataSource method trigger only; refresh, run or reload run nothing | `controldatasource-method-trigger-refresh-run` |
| P1 | Don't add queryKeyPrefix to an ordinary trigger; its result is filed under another key and every binding reads nothing | `dont-add-querykeyprefix-ordinary-trigger` |
| P1 | Use deleteFile per file, not resetMediaUploads, to remove one block's files; reset clears every block on the page | `deletefile-file-resetmediauploads-remove-one` |
| P1 | Point exportData at a data source on this page to export all records; a bound visible-rows list exports only the browser view | `point-exportdata-data-source-page` |
| P1 | Use REMOVE with a key, never CLEAR, to drop one local storage value; CLEAR wipes every key the app stored | `remove-key-never-clear-drop` |
| P1 | Filter long lists on the server (triggerInputCondition or searchField); a {{ }} filter over fetched rows sees one page | `filter-long-lists-server-triggerinputcondition` |
| P1 | Store a data source's resolvedFilter.filter as a string binding and IN lists flat; a nested list returns zero rows | `store-data-sources-resolvedfilter-filter` |
| P1 | Make a source page-scoped when its limit or offset binds to a Table or Repeatable's pagination state | `make-source-page-scoped-limit` |
| P1 | Read fetch-records rows at data.objects and the total at data.total; never bind an invented result field | `read-fetch-records-rows-data` |
| P1 | Run data-dependent work on the source's onSuccess, not onPageLoad; page-load queries are still outstanding there | `run-data-dependent-work-sources` |
| P1 | Don't seed a page variable's initialValue from another page variable; it reads nothing at init | `dont-seed-page-variables-initialvalue` |
| P1 | Seed boolean variables with "true" or "false" only; "0" or "no" start as true | `seed-boolean-variables-true-false` |
| P1 | Inside a row template read sibling blocks by plain id; never assemble runtime block ids from a row index | `inside-row-template-read-sibling` |
| P1 | Trigger a manual source before a block needs it, and use queryDisabled to hold an automatic source with empty inputs | `trigger-manual-source-before-block` |
| P1 | Bind an infinite Repeatable's source limit and offset to exactly its pagination pills; any expression around them stops paging | `bind-infinite-repeatables-source-limit` |

## CODE (55)

| Sev | Rule | Id |
|---|---|---|
| P0 | Use only operators in the condition menu; an unknown one like ICONTAINS throws and the whole condition tree reads false | `operators-condition-menu-unknown-one` |
| P1 | Custom CSS should be valid | `custom-css-valid` |
| P1 | Fix custom CSS marked invalid before publishing | `fix-custom-css-marked-invalid` |
| P1 | Fix custom CSS the save marked invalid (`additional.isCustomCSSValid: false`) | `fix-custom-css-save-marked` |
| P1 | Make a page function read its source in the body as `{{ e_<dsId>[…] }}`, so `dataSourceIds` is non-empty | `make-page-function-read-source` |
| P1 | Store flags as condition objects, never a raw `{{ a && b }}` string | `store-flags-condition-objects-never` |
| P1 | Test array emptiness with `.length == 0`, not an is-empty check | `test-array-emptiness-length-0` |
| P1 | Remove IIFEs and parser-breaking filter operators from bindings; move aggregation into a page function | `remove-iifes-parser-breaking-filter` |
| P1 | No early return followed by more logic | `early-return-followed-more-logic` |
| P1 | No window.open or document access in functions; use platform actions | `window-open-document-access-functions` |
| P1 | Page-load code never reads block state before blocks mount | `page-load-code-never-reads` |
| P1 | Variable types match their use (no .map on a string) | `variable-types-match-map-string` |
| P1 | Visibility operators and values match the bound property's type | `visibility-operators-values-match-bound` |
| P1 | Never leave `{{ }}` layout arithmetic inside display text | `never-leave-layout-arithmetic-inside` |
| P1 | Never put a // comment inside a {{ }} binding; it silently empties the value | `never-put-comment-inside-binding` |
| P1 | An automatic page function must not read a manual data source; it loses the dependency and goes blank after each refetch | `automatic-page-function-read-manual` |
| P1 | No literal date or timestamp stands for today or now; compute it at run time in the user's time zone, not UTC | `literal-date-timestamp-stands-today` |
| P1 | Mint record numbers on the server and show the returned code; never build them in the page with random, Date.now or count + 1 | `mint-record-numbers-server-show` |
| P1 | For a paginated source test emptiness on totalRecords or the first row's id; the pager wraps an undefined list as [null] so length is 1 | `paginated-source-test-emptiness-totalrecords` |
| P1 | Page and app scripts may reach only user, customer, environment and modules; they cannot read blocks, variables or sources | `page-app-scripts-may-reach` |
| P1 | Write controlBlockMethod's methodName as a literal; a binding there matches nothing and the step does nothing | `write-controlblockmethods-methodname-literal-binding` |
| P1 | No async work (await, fetch, a promise) inside a binding; bindings are synchronous | `async-work-await-fetch-promise` |
| P1 | Read a page function as func_<id>['value']; never call it with () | `read-page-function-func-id` |
| P1 | Never rely on a set-value action to fire the target's onChange; programmatic changes fire no user event | `never-rely-set-value-action` |
| P1 | Treat platform dates as epoch milliseconds, never seconds; a date-only string means midnight UTC | `treat-platform-dates-epoch-milliseconds` |
| P1 | Never read document, window, localStorage or fetch in a {{ }} binding; read-only evaluation answers undefined for all of them | `never-read-document-window-localstorage` |
| P1 | Wrap a condition stored in appearance.disabled, readOnly or loading as {type:'filter',payload}; a bare group is truthy forever | `wrap-condition-stored-appearance-disabled` |
| P1 | Write a disabled condition for when the control should NOT work; an inverted one kills it exactly when it is needed | `write-disabled-condition-control-work` |
| P1 | Treat a date field's epoch value as milliseconds when passing it on to an API | `treat-date-fields-epoch-value` |
| P1 | Never carry a {conditionalValueFilters, defaultValue} wrapper into appearance.disabled; it is not collapsed there and stays truthy | `never-carry-conditionalvaluefilters-defaultvalue-wrapper` |
| P1 | Gate a stepper's Next action with a runCondition; allowNavigation only blocks clicking the track | `gate-steppers-next-action-runcondition` |
| P1 | Match stepper visibility conditions on a step's value, never its label or an invented id | `match-stepper-visibility-conditions-steps` |
| P1 | Write an IN or NOT_IN list as a {{ [...] }} binding; a raw JSON array is wiped the first time a maker opens the condition | `write-list-binding-raw-json` |
| P1 | Put page-state logic in {type:'filter'}; a {type:'boolean'} payload holding an expression string always reads true | `put-page-state-logic-type` |
| P1 | Store a runCondition as a condition object; a bare string fails silently | `store-runcondition-condition-object-bare` |
| P1 | Don't let a later action depend on a debounce or throttle node; those run unawaited and the next one can't see their work | `dont-let-later-action-depend` |
| P1 | Write emitPageEvent eventType verbatim from the page's declared events, never as a binding or invented key | `write-emitpageevent-eventtype-verbatim-pages` |
| P1 | Signal executeScript failure through a page variable; a throw inside the script is caught and onErrorActions never fire | `signal-executescript-failure-through-page` |
| P1 | Reference entities in scripts by id, never by display name, and never put {{ }} inside a script string | `reference-entities-scripts-id-never` |
| P1 | Guard importObjects with a runCondition on objectId; an empty id stalls the whole chain silently | `guard-importobjects-runcondition-objectid-empty` |
| P1 | Use SET_IN and path for session storage, SET and key for local storage; the wrong vocabulary stores nothing | `set-path-session-storage-set` |
| P1 | Give every setPageVariable an operation valid for the variable's type; absent or misspelled silently does nothing | `give-setpagevariable-operation-valid-variables` |
| P1 | Wrap a single item as {{ [item] }} for array APPEND or PREPEND; a bare item is rejected and the array unchanged | `wrap-single-item-item-array` |
| P1 | Guard shareEntityRecord with a runCondition on entityId; an unloaded id reports success with no dialog | `guard-shareentityrecord-runcondition-entityid-unloaded` |
| P1 | Never return a Promise from a page function; it becomes undefined with no error, so do async work in a data source | `never-return-promise-page-function` |
| P1 | Gate a button on a validator with NOT_EQUAL "true", not EQUAL "false"; before the first run the value is undefined | `gate-button-validator-equal-true` |
| P1 | Trigger a manual validator after each field write and on onPageLoad; it never runs by itself | `trigger-manual-validator-after-field` |
| P1 | Guard every level of a nested binding read with ?.; a missing key voids the whole expression, its fallback included | `guard-level-nested-binding-read` |
| P1 | Test deviceContext biometric.available, not the biometric object, which is truthy on every web page | `test-devicecontext-biometric-available-biometric` |
| P1 | Compare envVariables against strings ('5', 'true'); a number or boolean comparison is always false | `compare-envvariables-against-strings-5` |
| P1 | Format dates with MM for month (not mm) and pass values with a time; a date-only value prints a day early west of UTC | `format-dates-mm-month-mm` |
| P1 | Never call utils.downloadFile from a displayed binding; it fires on every recompute | `never-call-utils-downloadfile-displayed` |
| P1 | Read a block's own value in its handlers as b_<id>['value'], never self, this or bare value, which clear silently | `read-blocks-own-value-handlers` |
| P1 | Use only preset names in formatDateByFormatType and convert ISO or epoch text to a Date first; relative presets throw on the wrong text | `preset-names-formatdatebyformattype-convert-iso` |
| P1 | Use /* */, never //, for comments inside {{ }}; bindings are joined onto one line and // empties the value | `never-comments-inside-bindings-joined` |

## NAV (36)

| Sev | Rule | Id |
|---|---|---|
| P0 | Give every back control an event; a back arrow with `events: []` is a dead control | `give-back-control-event-back` |
| P0 | Pair `navigateToSpecificPage: true` with a real `pageId` and fill every `:param` of the destination | `pair-navigatetospecificpage-true-real-pageid` |
| P0 | Link to this app's pages with `navigateToPage`, never `navigate` with a path like `/home` | `link-apps-pages-navigatetopage-never` |
| P0 | Keep a way to close a Modal: hideOnClickOutside, hideOnEscape or a wired close action | `keep-way-close-modal-hideonclickoutside` |
| P0 | Pass every page input a navigation item needs explicitly; page defaults apply in builder and preview, not published | `pass-page-input-navigation-item` |
| P0 | Fill every :param of the target page in navigateToPage and navigateBack pageParams; short params do nothing when published | `fill-param-target-page-navigatetopage` |
| P1 | No more than 8 navigation items at the first level | `more-8-navigation-items-first` |
| P1 | The page route tree has no problems (get_page_paths) | `page-route-tree-has-problems` |
| P1 | Wire every back control to `navigateBack`, never to `navigateToPage` | `wire-back-control-navigateback-never` |
| P1 | Move a hand-built app menu into the app menu with `apply_navigation_edits` and delete its blocks | `move-hand-built-app-menu` |
| P1 | Set a default page for logged-in users and one for logged-out users, both with static paths | `set-default-page-logged-users` |
| P1 | Make the logged-out default page public, or logged-out users land on a page they cannot open | `make-logged-out-default-page` |
| P1 | Point every menu item at a page that exists and that the people who see the item can open | `point-menu-item-page-exists` |
| P1 | Give every Custom navigation bar a module that exists; a missing or deleted module draws an empty strip with no error | `give-custom-navigation-bar-module` |
| P1 | Give every nav item and appearance entry an id; group children saved without ids can hide the whole web menu | `give-nav-item-appearance-entry` |
| P1 | Set a home page (defaultPageId) whose path has no : params; a new app starts with none | `set-home-page-defaultpageid-whose` |
| P1 | Point defaultPublicPageId at a public page that still exists; deleting a page does not clear it | `point-defaultpublicpageid-public-page-still` |
| P1 | Fill every : param of a PAGE menu item's path with a plain value; an empty one makes the click do nothing | `fill-param-page-menu-items` |
| P1 | Give each nav item permission a real permission group id; a wrong id hides the item from everyone | `give-nav-item-permission-real` |
| P1 | Never put a page id in a MODULE nav item's moduleId; it replaces that page's route and the page can stop opening | `never-put-page-id-module` |
| P1 | Don't build pages at login, signup, mfa-verification, forgot-password, update-password or reset-password; the platform serves them | `dont-build-pages-login-signup` |
| P1 | Add each new primary item to every navigation.appearance.<SM/MD/LG/XL>.primary list; those lists override navigation.primary | `add-new-primary-item-navigation` |
| P1 | Every page that opens another sends every input that page needs | `page-opens-another-sends-input` |
| P1 | Keep a NavigationContainer's navigationMenuId and header blockId on the same Navigation menu | `keep-navigationcontainers-navigationmenuid-header-blockid` |
| P1 | Replace a new Navigation's six seeded items (Home, Projects, Analytics...) instead of appending real ones | `replace-new-navigations-six-seeded` |
| P1 | Give every Navigation item a type, every group an items list, and label items variant custom | `give-navigation-item-type-group` |
| P1 | Make every Navigation page item's pageId resolve; a dead one loads the app's default page when published | `make-navigation-page-items-pageid` |
| P1 | Write navigateToPage history as literal push or replace; a binding skips the navigation entirely | `write-navigatetopage-history-literal-push` |
| P1 | Write external navigate paths with https:// and internal ones with a leading slash | `write-external-navigate-paths-https` |
| P1 | Never store a bare modifier (Shift) as a shortcut key; it fires on every keystroke | `never-store-bare-modifier-shift` |
| P1 | Make a detail page dynamic with a :param folder in its path, never a :param slug | `make-detail-page-dynamic-param` |
| P1 | Give every nav item a re-derived appearance entry, and every MODULE item its entityDetailsMap entry | `give-nav-item-re-derived` |
| P1 | Pass nav item pageInputs and pageParams the destination declares, as literals; a {{ }} there is stored as text | `pass-nav-item-pageinputs-pageparams` |
| P1 | Read path segments from pageParams and query params from declared pageInputs, never location.pathParams or location.search | `read-path-segments-pageparams-query` |
| P1 | Don't rely on app navigation or app variables on a public page an anonymous visitor opens; that layout has neither | `dont-rely-app-navigation-app` |
| P1 | End a custom login on a public page with a full document load, not a soft navigateToPage, so calls switch to /api | `end-custom-login-public-page` |

## AUTO (33)

| Sev | Rule | Id |
|---|---|---|
| P1 | Turn off input and output capture on nodes that carry secret keys so reporting never ingests them | `turn-off-input-output-capture` |
| P1 | Give every While loop a real exit or Max Iterations; a condition comparing a value with itself never ends | `give-while-loop-real-exit` |
| P1 | Turn on distribute load for Call Automation (Batch) when it waits for completion or runs IN_MEMORY | `turn-distribute-load-call-automation` |
| P1 | Split an automation that reaches 175 nodes; it slows execution and strains the environment | `split-automation-reaches-175-nodes` |
| P1 | Define every environment variable an automation reads on the Environment Variables page | `define-environment-variable-automation-reads` |
| P1 | Never hard-code passwords, secrets, tokens, client or account ids, endpoints or auth values in node inputs | `never-hard-code-passwords-secrets` |
| P1 | Don't nest a scope inside another scope | `dont-nest-scope-inside-another` |
| P1 | Turn on DLQ tracking (enableDlqTracking) when polling event streams, or failed events are lost | `turn-dlq-tracking-enabledlqtracking-polling` |
| P1 | Never run an analytics query inside a For Each loop | `never-run-analytics-query-inside` |
| P1 | Never schedule an automation more often than once a minute | `never-schedule-automation-more-often` |
| P1 | Map only a List or Array into a For Each loop | `map-list-array-loop` |
| P1 | Give every Wait for Signal action a non-zero timeout | `give-wait-signal-action-non` |
| P1 | Never create records in the same object from parallel branches | `never-create-records-same-object` |
| P1 | Never create in one parallel branch while another updates the same object | `never-create-one-parallel-branch` |
| P1 | Build the full list and write Excel once outside the loop, never row by row inside it | `build-full-list-write-excel` |
| P1 | Use Iterate over rows, not Extract data from sheet, for Excel files that can be large | `iterate-over-rows-extract-data` |
| P1 | Turn on streaming for Excel Iterate over rows | `turn-streaming-excel-iterate-over` |
| P1 | Prefer structured filters or parameterised queries over raw SQL execute actions | `prefer-structured-filters-parameterised-queries` |
| P1 | Break any Call Automation cycle where a downstream automation calls this one back | `break-call-automation-cycle-where` |
| P1 | Never write to the object or stream that triggered the automation, directly or through a callee | `never-write-object-stream-triggered` |
| P1 | Never call Thread.sleep or similar in Groovy code; use a Delay node, a signal or a retry policy | `never-call-thread-sleep-similar` |
| P1 | Assume an automation an app or agent calls runs IN_MEMORY: 5-minute timeout and 256 MiB budget, whatever mode it shows | `assume-automation-app-agent-calls` |
| P1 | Keep waits in an automation an app calls under 2 minutes; put long waits in the node's retry config | `keep-waits-automation-app-calls` |
| P1 | Keep an endpoint-fronted automation shorter than the endpoint timeout (often 30 s), or its runs are cancelled | `keep-endpoint-fronted-automation-shorter` |
| P1 | Never have an automation call itself to fetch the next page; page inside one run with a loop | `never-have-automation-call-itself` |
| P1 | Pass a whole list to a child automation instead of calling it once per record; call it async if nothing reads the output | `pass-whole-list-child-automation` |
| P1 | Count database and external calls per run, not loop turns; a loop that batches but still calls once per item is not fixed | `count-database-external-calls-run` |
| P1 | Give every record read in an automation a date filter, with a default range when the caller passes none | `give-record-read-automation-date` |
| P1 | Process and write each batch as you go; never collect every row into one list first | `process-write-batch-you-go` |
| P1 | Loop over a list rather than until a condition; if a condition loop stays, cap its turns | `loop-over-list-rather-until` |
| P1 | Set a failure alert on the Alerts tab for every scheduled or client-facing automation | `set-failure-alert-alerts-tab` |
| P1 | Give LLM steps an error path, and handle predictable bad input (a locked PDF) without crashing the run | `give-llm-steps-error-path` |
| P1 | Download a file once before the loop, never inside it | `download-file-once-before-loop` |

## STATE (27)

| Sev | Rule | Id |
|---|---|---|
| P0 | Never bind appearance.loading to a value that stays true; the button never presses | `never-bind-appearance-loading-value` |
| P0 | Set a Table's isDataEmpty to a row-count test; unset shows the empty state forever, a missing-data test shows it before load | `set-tables-isdataempty-row-count` |
| P0 | Put a step that must not run on failure in the failing node's onSuccessActions; sibling actions run even after an error | `put-step-run-failure-failing` |
| P1 | Add empty state condition when using empty state slot in tables | `add-empty-state-condition-empty` |
| P1 | Every data-bound block has a fallback or an error block driven by failureEvents | `data-bound-block-has-fallback` |
| P1 | Mutations have onErrorActions or the source has failureEvents | `mutations-have-onerroractions-source-has` |
| P1 | Show the empty state only when the source succeeded; a failed or refused answer never reads as no items yet | `show-empty-state-source-succeeded` |
| P1 | After a successful submit, close the modal or reset the form, and disable submit while the write runs, so no duplicate booking | `after-successful-submit-close-modal` |
| P1 | Guard each create or save tap with a runCondition on the source's isLoading and send a client request id so repeats are ignored | `guard-create-save-tap-runcondition` |
| P1 | Bind each upload slot to the upload's uploading and error state (progress, failed, retry) and disable Continue or Save while any upload runs | `bind-upload-slot-uploads-uploading` |
| P1 | Format-check every field whose name implies a format: email, phone of 7 to 15 digits, number in range, a real date | `format-check-field-whose-name` |
| P1 | Never clear a form's fields before its write resolves | `never-clear-forms-fields-before` |
| P1 | Remove a new Form's seeded 'Form submitted successfully' notification unless a real save runs before it | `remove-new-forms-seeded-form` |
| P1 | Write and read a value pages share under one name in one store (app variable, session, local storage, page input) on every page | `write-read-value-pages-share` |
| P1 | Reset the variable bound to a ConnectionFormModal's isOpen in On Close; it opens on change, so a leftover true never reopens it | `reset-variable-bound-connectionformmodals-isopen` |
| P1 | Set resetFormWhenHidden false on a Form inside a Modal or Drawer whose typed values must survive closing it | `set-resetformwhenhidden-false-form-inside` |
| P1 | Use a validation rule, not required, to force a box ticked or a toggle on; required passes when it is off | `validation-rule-required-force-box` |
| P1 | Write form validationRules for the VALID state; a rule written for the invalid state passes every bad value | `write-form-validationrules-valid-state` |
| P1 | Pair date field minDate and maxDate with dateRangeLimit, or out-of-range values from defaults or bindings submit | `pair-date-field-mindate-maxdate` |
| P1 | Don't rely on required for an OTP field; a single digit passes, so validate the full length | `dont-rely-required-otp-field` |
| P1 | Give a CONTENT Loader styles.width w-full and a real height; a w-fit skeleton renders nothing | `give-content-loader-styles-width` |
| P1 | Test emptiness on the bound row path plus ['length'], never data['length'] on the envelope or data MISSING | `test-emptiness-bound-row-path` |
| P1 | Hang refetch success toasts and retries on the data source's own onSuccess and onFailure, not on a controlDataSource node | `hang-refetch-success-toasts-retries` |
| P1 | Check mediaUploads errors after an upload; maxFiles drops extra files silently and success fires on partial uploads | `check-mediauploads-errors-after-upload` |
| P1 | Save unsaved input on the action that navigates away; there is no leave or unload event, except the Android back button a mobile page takes with the onPageBack trigger | `save-unsaved-input-action-navigates` |
| P1 | Give bindings on required page inputs a fallback or an on-page message; required stops no navigation | `give-bindings-required-page-inputs` |
| P1 | Read upload failures from mediaUploads errors[blockId], never an entry's error or hasError | `read-upload-failures-mediauploads-errors` |

## PERF (15)

| Sev | Rule | Id |
|---|---|---|
| P0 | A hidden subtree of tens of blocks, or one bound to a heavy query, still ships | `hidden-subtree-tens-blocks-one` |
| P1 | Remove always hidden blocks | `remove-always-hidden-blocks` |
| P1 | Keep action delays at 200 ms or less | `keep-action-delays-200-ms` |
| P1 | Limit Number of Table Columns Displayed | `limit-number-table-columns-displayed` |
| P1 | Limit the total number of blocks under 500 per page | `limit-total-number-blocks-under` |
| P1 | Keep data sources under 50 per page | `keep-data-sources-under-50` |
| P1 | Keep each page at or under 100 data sources (hard cap) | `keep-page-under-100-data` |
| P1 | Search and filter inputs debounce 250 to 500 ms before refetching | `search-filter-inputs-debounce-250` |
| P1 | No more than 3 sources run on page load, fewer if synchronous | `more-3-sources-run-page` |
| P1 | No base64 or data: images, or large inline blobs, in block props or page variables; upload the file and use its URL | `base64-data-images-large-inline` |
| P1 | A visibility or run condition that reads a variable nothing ever writes is a constant; the block is always hidden or always shown | `visibility-run-condition-reads-variable` |
| P1 | Hold only edited fields keyed by row id in a draft variable, never a full copy of every row | `hold-edited-fields-keyed-row` |
| P1 | Never cache approval state, stock, prices or a read that feeds a write | `never-cache-approval-state-stock` |
| P1 | Don't set a Repeatable's containerId while the list's own height is clamped; the render window freezes | `dont-set-repeatables-containerid-while` |
| P1 | Don't set flags.shouldUseBuiltDependencies true on a hand-assembled page; bindings stop updating | `dont-set-flags-shouldusebuiltdependencies-true` |

## AGENT (14)

| Sev | Rule | Id |
|---|---|---|
| P1 | Turn on at least one guardrail: blocked messaging, denied topics, word filter, PII redaction or content filter | `turn-least-one-guardrail-blocked` |
| P1 | Give the agent a clear, unambiguous name, goals, role and instructions | `give-agent-clear-unambiguous-name` |
| P1 | Give every app an agent tool uses an active runtime connection | `give-app-agent-tool-uses` |
| P1 | Mask PII when indexing knowledge and in agent queries | `mask-pii-indexing-knowledge-agent` |
| P1 | Move a task's only tool up to an agent-level tool | `move-tasks-tool-up-agent` |
| P1 | Give every agent task and tool a clear name and a description of when to use it | `give-agent-task-tool-clear` |
| P1 | Expose complex operations to an agent through an automation, not as raw tools | `expose-complex-operations-agent-through` |
| P1 | Give an agent an automation tool instead of indexing an object past a few thousand records as knowledge | `give-agent-automation-tool-instead` |
| P1 | Attach every skill and tool the agent's instructions name, under the exact name the model sees | `attach-skill-tool-agents-instructions` |
| P1 | Resolve pairs of absolute rules (NEVER, ALWAYS, MUST) in agent instructions and skills that order different actions | `resolve-pairs-absolute-rules-never` |
| P1 | Remove tool descriptions that tell the agent to invent data rather than ask or say not found | `remove-tool-descriptions-tell-agent` |
| P1 | Remove tools the agent has no use for; an IngestKnowledge tool lets any user add files to the shared knowledge | `remove-tools-agent-has-ingestknowledge` |
| P1 | Never rely on a tool description to hide data; restrict it in the tool or the connection's permissions | `never-rely-tool-description-hide` |
| P1 | Keep personal names, emails, internal URLs and ticket ids out of agent prompts, and add a rule against revealing them | `keep-personal-names-emails-internal` |

## LAYOUT (13)

| Sev | Rule | Id |
|---|---|---|
| P0 | Give a PAGE-mode Repeatable an explicit height or minHeight on itself or a parent; otherwise only the pager renders and rows are blank | `give-page-mode-repeatable-explicit` |
| P1 | Give a chart using h-full or a percentage height a parent with a fixed height | `give-chart-h-full-percentage` |
| P1 | Give images in an export header or footer a fixed height | `give-images-export-header-footer` |
| P1 | Add at least minHeight or maxHeight for vertical repeatable | `add-least-minheight-maxheight-vertical` |
| P1 | Add at least min or max width for horizontal repeatable | `add-least-min-max-width` |
| P1 | Put sticky CTAs in the footer socket, not as the body's last child | `put-sticky-ctas-footer-socket` |
| P1 | List every child of the base parent in a device's own copy of that parent (content.blockIds), or a new child is invisible on that device | `list-child-base-parent-devices` |
| P1 | Keep per-device overrides to presentation (style, visibility, text); flag overrides of data binding, defaults, module or child refs | `keep-device-overrides-presentation-style` |
| P1 | A page meant for PDF export has no iframe or fixed-height box that scrolls inside it; a scrolling box prints as one page | `page-meant-pdf-export-has` |
| P1 | When root_id has h-full, give each direct child flex-shrink-0 or unset the root height; else sections with overflow hidden cut content | `root-id-has-h-full` |
| P1 | Keep a Calendar's h-full only under a parent with a resolvable height; otherwise the calendar collapses to nothing | `keep-calendars-h-full-under` |
| P1 | Put a real visible block inside header_id; an empty header shows in the builder but is absent when published | `put-real-visible-block-inside` |
| P1 | Pair a fixed height with the same minHeight or flex-shrink-0 on charts and loaders in a column Stack, or they shrink | `pair-fixed-height-same-minheight` |

## COPY (8)

| Sev | Rule | Id |
|---|---|---|
| P1 | Names start with a letter, have 3+ characters, use only letters, digits and underscores, avoid reserved words | `names-start-letter-have-3` |
| P1 | Never switch language with a locale condition inside block text; translate through the app's namespaces | `never-switch-language-locale-condition` |
| P1 | Set defaultLocale, the language the source text is in, whenever supportedLocales is set | `set-defaultlocale-language-source-text` |
| P1 | Bind a Tag label or Typography value to a string field; a bound object shows [object Object] or raw JSON | `bind-tag-label-typography-value` |
| P1 | Replace the seeded Typography text Hello {{ userContext.name or 'world' }}; it renders in the published app | `replace-seeded-typography-text-hello` |
| P1 | Build a real confirm step (a Modal) for destructive actions; an action's confirmation field is never read | `build-real-confirm-step-modal` |
| P1 | Translate text through namespace rows, never a {{ lang === 'ar' ? ... }} ternary | `translate-text-through-namespace-rows` |
| P1 | Keep every translated key in the default locale row; saving another locale prunes keys the default row lacks | `keep-translated-key-default-locale` |

## FILES (7)

| Sev | Rule | Id |
|---|---|---|
| P0 | Set an explicit private file visibility (USER) on every upload action for identity or personal documents; never rely on the platform default | `set-explicit-private-file-visibility` |
| P1 | No stored file URL in a private app starts with /api-endpoint/external or /auth; files uploaded from a public app carry it and 404 elsewhere | `stored-file-url-private-app` |
| P1 | Keep private documents out of builder-panel uploads (Image, Lottie, PDF viewer, Avatar); they are stored public-read | `keep-private-documents-out-builder` |
| P1 | Set file visibility explicitly on each FileUpload block; blocks nobody reopened keep the old runtime default, not the app setting | `set-file-visibility-explicitly-fileupload` |
| P1 | A maker-set upload folder path is a plain relative path: no leading slash, no .., no binding that can resolve to either | `maker-set-upload-folder-path` |
| P1 | Give every Control Media Uploads action onErrorActions with a message; rejected files and a denied camera show no toast | `give-control-media-uploads-action` |
| P1 | Show anonymous visitors only PUBLIC files; USER, APPLICATION and ALL_USERS files fail to load on a public page | `show-anonymous-visitors-public-files` |

## OBJ (7)

| Sev | Rule | Id |
|---|---|---|
| P1 | Never update a JSON-store object through analytics nodes; those updates do not show | `never-update-json-store-object` |
| P1 | Store a choice from a user-editable list (status, stage, tag) as the option's id, not its copied text | `store-choice-user-editable-list` |
| P1 | Index every field a list filters or sorts on, equality fields first; at most five custom indexes per object | `index-field-list-filters-sorts` |
| P1 | Make several-field uniqueness one unique index over those fields, never uniqueKey on each field | `make-several-field-uniqueness-one` |
| P1 | Never mark a field secure when a lookup, duplicate check or filter reads it; secure values match no filter | `never-mark-field-secure-lookup` |
| P1 | Store money as integer minor units with a currency code, never a float | `store-money-integer-minor-units` |
| P1 | Give every user-owned object an owner field set from USER.id at create; the caller never sends it | `give-user-owned-object-owner` |

## EXPORT (6)

| Sev | Rule | Id |
|---|---|---|
| P1 | Point exportLayout header and footer at existing blocks; a missing id reflows the print with a blank band | `point-exportlayout-header-footer-existing` |
| P1 | Put print-only content in the export header or footer; exportLayout.body blocks are pruned as unreachable | `put-print-content-export-header` |
| P1 | Set the export ready signal (globalThis.__UA_EXPORT_READY__ = true) on the data source's success; the node timeout is a sleep | `set-export-ready-signal-globalthis` |
| P1 | Keep exported content out of scroll containers and iframes; the first sheet edge cuts them | `keep-exported-content-out-scroll` |
| P1 | Don't use 100vh or h-full chains on an exported page; under print they are one sheet tall and clip the rest | `dont-100vh-h-full-chains` |
| P1 | Give the export node a full page object (format, layout, timeout) and a unique fileName per page | `give-export-node-full-page` |

## BUILD (4)

| Sev | Rule | Id |
|---|---|---|
| P1 | Use what the platform offers, not scripts, click or key listeners, timers, watchers, fake key presses or CSS that patch or hide what it does; a workaround breaks quietly when the platform changes | `use-platform-not-workarounds` |
| P1 | Keep a value that matters in one saved record every screen reads; not only in page memory, browser storage or two copies that drift | `keep-state-in-one-saved-record` |
| P1 | Pass ids, the host and the user into the page; never work them out from the web address, the app around it or fixed demo names | `pass-context-never-guess-it` |
| P1 | Show done, failed or slow from the real state the server reports, never from a timer or a fixed schedule, and stop checking when the work ends | `wait-on-server-state-not-time` |

## INTENT (4)

| Sev | Rule | Id |
|---|---|---|
| P1 | Each data-bound query answers the page's purpose (e.g. a user's requests filtered by user) | `data-bound-query-answers-pages` |
| P1 | Bind dynamic regions (carousels, tiles, charts, counts, badges) to data; no fixed slides, made-up arrays or design sample images | `bind-dynamic-regions-carousels-tiles` |
| P1 | On a page shown inside a chat message keep every declared input, page event and button message text the agent routes on | `page-shown-inside-chat-message` |
| P1 | Every starter, card or promise a chat page offers maps to a tool its AI agent has | `starter-card-promise-chat-page` |

## THEME (4)

| Sev | Rule | Id |
|---|---|---|
| P0 | Never put an underscore token name in a Tailwind arbitrary class (bg-[var(--x_y)]); it breaks the app's whole stylesheet | `never-put-underscore-token-name` |
| P1 | Don't pick text-white from the colour picker for typography | `dont-pick-text-white-colour` |
| P1 | Fix style values stored as character-indexed objects like `{"0":"b","1":"g"}` | `fix-style-values-stored-character` |
| P1 | Point the app at a theme id that exists on the tenant; a missing theme falls back to the default purple | `point-app-theme-id-exists` |

## A11Y (2)

| Sev | Rule | Id |
|---|---|---|
| P1 | Give every IconButton a tooltip add-on; the icon is its only name otherwise | `give-iconbutton-tooltip-add-icon` |
| P1 | Replace an Image's seeded alt text "placeholder" with a real description, or empty alt for decoration | `replace-images-seeded-alt-text` |
