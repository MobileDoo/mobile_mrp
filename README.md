# Mobile Manufacturing

![Odoo 17.0](https://img.shields.io/badge/Odoo-17.0-714B67) ![License LGPL-3](https://img.shields.io/badge/license-LGPL--3-blue) ![Version 17.0.1.0.0](https://img.shields.io/badge/version-17.0.1.0.0-informational)

> Work orders on the shop floor in the MobileDoo app: start, pause, done.

Odoo 17 addon of [MobileDoo](https://github.com/MobileDoo) (`mobile_mrp`).

## Overview

Work orders on the shop floor in the MobileDoo app. Operators see what is to do, and start, pause and finish a work order from the
phone, with Odoo's own methods, so time tracking and the state of the manufacturing order follow exactly as on the web.

## Features

- **To do**: open work orders of open manufacturing orders, earliest first, searchable by work order, manufacturing order, product or
  work center.
- **Mine**: the work orders the user is timing right now.
- **Start / Pause / Done** on the card and the detail, in place of the form's buttons. They run `button_start`, `button_pending` and
  `button_finish`: productivity lines, the duration, the manufacturing order's state and the next work orders are handled by Odoo.
- Odoo Community has no start and stop on the work order form (they are on the lines of the manufacturing order, and on Enterprise's
  tablet view): the app gives them to Community too.
- Home tile and bottom tab *Work orders*.

## Requirements

| | |
|---|---|
| Odoo | 17.0 (Community or Enterprise) |
| Odoo modules | `mrp` |
| MobileDoo addons | [`mobile_connector`](https://github.com/MobileDoo/mobile_connector/tree/17.0) (same branch) |
| Client | the [MobileDoo](https://github.com/MobileDoo) app for Android and iPhone |

This branch targets **Odoo 17** only; use the branch of your Odoo version.

## Installation

```bash
git clone --branch 17.0 https://github.com/MobileDoo/mobile_mrp.git
git clone --branch 17.0 https://github.com/MobileDoo/mobile_connector.git
# add the cloned folders to addons_path in odoo.conf, then:
odoo -d <database> -i mobile_mrp --stop-after-init
```

The addon is the `mobile_mrp/` folder at the root of the repository, so the repository folder itself can go on `addons_path`.

`auto_install` is set: Odoo installs `mobile_mrp` by itself as soon as all its dependencies are installed, so putting the folders on `addons_path` and updating the Apps list is enough.

To upgrade after pulling a newer version: `odoo -d <database> -u mobile_mrp --stop-after-init`.

### Full installation guide

Step by step, from the modules to the phones: server configuration, rights, home screens per role, push notifications and an acceptance checklist. [Installation guide](https://mobiledoo.pages.dev/install/) ([PDF](https://mobiledoo.pages.dev/install/MobileDoo-00-Installation-Guide.pdf)), also in Vietnamese: [Hướng dẫn cài đặt](https://mobiledoo.pages.dev/install/vi/).

### User guide

How each person uses the app day to day, one chapter per role (employees, managers, salespeople, warehouse, drivers, field service, factory). For `mobile_mrp`, read chapter **3.8 Factory workers**: [User guide](https://mobiledoo.pages.dev/guide/#s3-8) ([PDF](https://mobiledoo.pages.dev/guide/MobileDoo-User-Guide.pdf)), also in Vietnamese: [Hướng dẫn sử dụng](https://mobiledoo.pages.dev/guide/vi/) ([PDF](https://mobiledoo.pages.dev/guide/MobileDoo-Huong-dan-su-dung.pdf)).

### Video guides

Short videos of the web and the mobile app, with English and Vietnamese subtitles, in the YouTube playlist [MobileDoo User guide](https://www.youtube.com/watch?v=KxSjWSjO9VM&list=PLKy9BYKGzR5w).

## Get the app and the guides

| Android | iPhone | Video guides | User guide |
|---|---|---|---|
| ![QR code of MobileDoo on Google Play](mobile_mrp/static/description/google-play-qr.png) | ![QR code of MobileDoo on the App Store](mobile_mrp/static/description/app-store-qr.png) | ![QR code of the video guides on YouTube](mobile_mrp/static/description/youtube-qr.png) | ![QR code of the MobileDoo user guide](mobile_mrp/static/description/user-guide-qr.png) |
| [MobileDoo on Google Play](https://play.google.com/store/apps/details?id=com.mobiledoo&hl=en) | [MobileDoo on the App Store](https://apps.apple.com/app/id6825443302) | [Playlist on YouTube](https://www.youtube.com/watch?v=KxSjWSjO9VM&list=PLKy9BYKGzR5w) | [User guide](https://mobiledoo.pages.dev/guide/) |

Scan a code with the camera of the phone, or open its link.

Open the app, scan the QR code of *Settings › Mobile* in Odoo (or type the server address) and sign in with your Odoo account.

## How it works

| Piece | Technical detail |
|---|---|
| Record service | `workorders` on `mrp.workorder`: scopes `todo` and `mine` (capability `view`) |
| Services | `mobile.workorder.service` (`_mobile_domain`, `_mobile_search_domain`, `_mobile_buttons`, `_mobile_run_button`) |
| Routes | Generic `/records/workorders/*` |

Fields missing in an Odoo version are skipped, so the same service runs on every supported version.

### Capabilities

| Capability | Granted when |
|---|---|
| `view` | member of `mrp.group_mrp_user` with read access to `mrp.workorder` |

## Security

No groups, ACLs or data are added; every call runs as the signed-in user with Odoo's access rights and record rules on
`mrp.workorder`.

## Extending

Change the lists with `_mobile_domain(scope, params)` and the buttons with `_mobile_buttons(record, buttons)`; run your own button in
`_mobile_run_button(record, name)`.

## Contributing

Issues and pull requests are welcome. Open pull requests against the branch of the Odoo version you are fixing (this one is `17.0`) and
keep the change inside the `mobile_mrp/` folder.

These repositories are published from MobileDoo's development repository, which remains the source of truth. A merged pull request is
taken back there, and the branches of the other Odoo versions are updated by the maintainers, so a fix is usually welcome even if you can
only test it on one version. `README.md` and `LICENSE` are generated at each release; changes to them are not carried back.

## License

LGPL-3: see [LICENSE](LICENSE).
