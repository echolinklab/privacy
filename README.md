# EchoLinkLab — privacy & legal pages

Public repository for the privacy policy, support page and terms of use of every
EchoLinkLab app. Everything here is static HTML served by GitHub Pages, so the
same URLs can be handed to App Store Connect and embedded in the apps.

## Layout

One directory per app, named with the app slug used on
[echolinklab.com](https://echolinklab.com/apps/):

    <app-slug>/index.html                  redirects to the reader's language
    <app-slug>/privacy-policy.html         English (base file, no suffix)
    <app-slug>/privacy-policy-<loc>.html   one file per other language
    <app-slug>/support[-<loc>].html        support / contact page
    <app-slug>/terms[-<loc>].html          terms of use page
    tools/gen_pages.py                     generator: edit copy, re-run, commit

Supported locales (13): `en` `zh-Hans` `zh-Hant` `de` `fr` `ja` `ko` `ar` `es`
`pt` `th` `vi` `ms`. Arabic pages use `dir="rtl"`.

## Apps

| App | Directory | Privacy policy URL used by the app |
| --- | --- | --- |
| DualView Camera (双视相机) | [`dualview/`](dualview/index.html) | <https://echolinklab.github.io/privacy/dualview/> |

## Editing

All wording lives in the `CONTENT` table of `tools/gen_pages.py` — one entry per
document per locale. After editing:

```sh
python3 tools/gen_pages.py dualview     # regenerates every file in dualview/
```

Then commit both the generator and the regenerated HTML. Do not hand-edit the
HTML files; the next run would overwrite them.

## Rules the pages must keep

* No claim of analytics, advertising SDKs, accounts or backend servers unless
  the app actually has them.
* Every network use (currently only StoreKit price loading, purchase and
  restore) is disclosed in the privacy page.
* Permission purpose strings in each app's `Info.plist` must match the wording
  of the permission section.
* If a feature ever starts sending content off device, the pages, the App
  Store privacy labels and the in-app copy must be updated in the same release.

Contact: <simplelife_privacy@126.com>

© 2026 EchoLinkLab
