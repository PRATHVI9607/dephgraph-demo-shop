# dephgraph-demo-shop

dephgraph-demo-shop: a tiny shop (Flask API + Node storefront) whose dependencies are pinned to old versions with published advisories, used to demo DephGraph. **Do not deploy.**

| Service | Folder | Manifests |
|---------|--------|-----------|
| api | `api/` | `requirements.txt` |
| web | `web/` | `package.json`, `package-lock.json` |

Demo branch: `add-xml-import` adds vulnerable dependencies to `api`, to show the DephGraph PR gate.
