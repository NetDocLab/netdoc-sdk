# Changelog

## [3.2.0](https://github.com/NetDocLab/netdoc-sdk/compare/v3.1.0...v3.2.0) (2027-01-02)


### Features

* update API from backend ([61d895d](https://github.com/NetDocLab/netdoc-sdk/commit/61d895df65ec6f3436a53b6484ab595097cea4a3))
* update API from backend ([4bc0691](https://github.com/NetDocLab/netdoc-sdk/commit/4bc069116719f78ad3d83d3490457b42da448531))

## [3.1.0](https://github.com/NetDocLab/netdoc-sdk/compare/v3.0.0...v3.1.0) (2027-01-01)


### Features

* update API from backend ([c74716a](https://github.com/NetDocLab/netdoc-sdk/commit/c74716a45582bb77a73fc999706c572b8241a0da))
* update API from backend ([43cb483](https://github.com/NetDocLab/netdoc-sdk/commit/43cb4837a5c8dc82c29b1375d809b296ad19d67e))

## [3.0.0](https://github.com/NetDocLab/netdoc-sdk/compare/v2.0.1...v3.0.0) (2026-12-29)


### ⚠ BREAKING CHANGES

* **snapshots:** return the counters from snapshot stats

### Bug Fixes

* **snapshots:** return the counters from snapshot stats ([0c8a545](https://github.com/NetDocLab/netdoc-sdk/commit/0c8a545fa549d8cbfe18ccda5a3d4241c3fa5f5e))

## [2.0.1](https://github.com/NetDocLab/netdoc-sdk/compare/v2.0.0...v2.0.1) (2026-12-29)


### Documentation

* restore the separator before Releasing ([755979d](https://github.com/NetDocLab/netdoc-sdk/commit/755979d477b7d3e348be0531ecfdfd29fb4df989))

## [2.0.0](https://github.com/NetDocLab/netdoc-sdk/compare/v1.1.2...v2.0.0) (2026-12-29)


### ⚠ BREAKING CHANGES

* **errors:** remove the detail alias of NetDocError
* **errors:** exceptions no longer take detail; ValidationError.errors holds the messages by field.

### Features

* **errors:** read title and errors from the API ([9d7e185](https://github.com/NetDocLab/netdoc-sdk/commit/9d7e185e6741c7d94e89c45917fad6b9a5148507))


### Bug Fixes

* **api:** regenerate from the backend specification ([af81559](https://github.com/NetDocLab/netdoc-sdk/commit/af81559e998fb9009a4be755024a5cfdd80d5096))


### Documentation

* align the MkDocs configuration ([941f28d](https://github.com/NetDocLab/netdoc-sdk/commit/941f28d6136b426636efaf8d85e32c90be84d91d))
* align the MkDocs configuration with the other components ([f336f54](https://github.com/NetDocLab/netdoc-sdk/commit/f336f547a5be4fa08bcac3330f735402b28c3e2b))
* fail the build on broken links and anchors ([f485e9e](https://github.com/NetDocLab/netdoc-sdk/commit/f485e9e99ed526d590185aeddedecc8e755c0beb))


### Code Refactoring

* **errors:** remove the detail alias of NetDocError ([c4d585c](https://github.com/NetDocLab/netdoc-sdk/commit/c4d585cbc6c04460bd11d6bd6f30adc4d9ab3fdc))

## [1.1.2](https://github.com/NetDocLab/netdoc-sdk/compare/v1.1.1...v1.1.2) (2026-12-28)


### Documentation

* add and shorten the comments of the library ([6c139fd](https://github.com/NetDocLab/netdoc-sdk/commit/6c139fd5ec33cf9b68c438e548605cc2d79851bf))
* add short comments across the repository ([f45621f](https://github.com/NetDocLab/netdoc-sdk/commit/f45621fc018b1bee8aa982ce05bacddec28dd21f))
* **generator:** emit docstrings in the generated files ([5ea1a55](https://github.com/NetDocLab/netdoc-sdk/commit/5ea1a55bc1f9ee56a757b4aa00dd7f204c726094))

## [1.1.1](https://github.com/NetDocLab/netdoc-sdk/compare/v1.1.0...v1.1.1) (2026-12-27)


### Bug Fixes

* **build:** restore the tool.poetry name needed by the dev SBOM ([f23997b](https://github.com/NetDocLab/netdoc-sdk/commit/f23997beb3301a636f2a86574f3499275584c601))
* code review of the SDK (secret redaction, tests, docs) ([f43324e](https://github.com/NetDocLab/netdoc-sdk/commit/f43324e749d370ac3ce82b64e996505ac6e55893))
* **models:** do not quote input values in validation errors ([b77c103](https://github.com/NetDocLab/netdoc-sdk/commit/b77c1038a468727d0afa17193f1604b1f1020f28))
* **models:** hide job claim credentials from repr ([cb39451](https://github.com/NetDocLab/netdoc-sdk/commit/cb394514f3d743cad53f0cb7ddde38e7f18f5a0f))


### Documentation

* describe where the field errors of a ValidationError are ([6b8ba56](https://github.com/NetDocLab/netdoc-sdk/commit/6b8ba56794ae77958cd4b1d2bb416c8a5931460a))
* update contributing guide for the new test layout ([1d7daa9](https://github.com/NetDocLab/netdoc-sdk/commit/1d7daa91603be6c2a21a8a662a4cf23b0aafacc2))
* update SBOM ([506d748](https://github.com/NetDocLab/netdoc-sdk/commit/506d748ef68b9aa44c203c2923e1b57b911cce18))

## [1.1.0](https://github.com/NetDocLab/netdoc-sdk/compare/v1.0.0...v1.1.0) (2026-12-27)


### Features

* **models:** use IP address types for ARP and ND entries ([#117](https://github.com/NetDocLab/netdoc-sdk/issues/117)) ([2c64994](https://github.com/NetDocLab/netdoc-sdk/commit/2c649941b61c7d82eb41aa90d913d0ae910f2b6a))
* **models:** use SecretStr for passwords and secrets ([5a6dce6](https://github.com/NetDocLab/netdoc-sdk/commit/5a6dce66d42e97d4ef3688916cf68e4edb5c8758))


### Bug Fixes

* **models:** hide tokens from repr ([359eaf6](https://github.com/NetDocLab/netdoc-sdk/commit/359eaf6741dd0c64a9db03c91ca16752aa3ebb8d))

## [1.0.0](https://github.com/NetDocLab/netdoc-sdk/compare/v0.8.3...v1.0.0) (2026-12-27)


### ⚠ BREAKING CHANGES

* Severity is removed from netdoc_sdk.models.core. Use LogLevelEnum from the generated models.

### Bug Fixes

* second SDK code review ([#119](https://github.com/NetDocLab/netdoc-sdk/issues/119)) ([52ba7ef](https://github.com/NetDocLab/netdoc-sdk/commit/52ba7eff6c9d2de1ca8cb7ec8d377a3b43c97956))

## [0.8.3](https://github.com/NetDocLab/netdoc-sdk/compare/v0.8.2...v0.8.3) (2026-12-27)


### Bug Fixes

* apply the SDK code review ([#115](https://github.com/NetDocLab/netdoc-sdk/issues/115)) ([9fea711](https://github.com/NetDocLab/netdoc-sdk/commit/9fea71136d27ffc4069969b76f60b85d7146e7b9))

## [0.8.2](https://github.com/NetDocLab/netdoc-sdk/compare/v0.8.1...v0.8.2) (2026-12-22)


### Bug Fixes

* update dependencies ([75ec44b](https://github.com/NetDocLab/netdoc-sdk/commit/75ec44b046d0284bf4ea3b2605a9da6879ad3f14))
* update dependencies ([3f77f99](https://github.com/NetDocLab/netdoc-sdk/commit/3f77f99e453bff9291b8dccd5a77e9b881f86ba9))

## [0.8.1](https://github.com/NetDocLab/netdoc-sdk/compare/v0.8.0...v0.8.1) (2026-12-22)


### Bug Fixes

* update dependencies ([59f8a43](https://github.com/NetDocLab/netdoc-sdk/commit/59f8a431059e0c07f612f2f79df27533508a769a))
* update dependencies ([663b44b](https://github.com/NetDocLab/netdoc-sdk/commit/663b44befe681fdd568e75601a7a0ed621bc788f))

## [0.8.0](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.7...v0.8.0) (2026-12-17)


### Features

* feat:  ([318fc03](https://github.com/NetDocLab/netdoc-sdk/commit/318fc0316a3db819af3f0bd5654977495a908949))


### Bug Fixes

* lintin ([d431f83](https://github.com/NetDocLab/netdoc-sdk/commit/d431f83c08ba485869489fec7487520946ad5d5c))
* update from openapi ([a13e0ab](https://github.com/NetDocLab/netdoc-sdk/commit/a13e0ab03055e1e1bbea3a138495f5bfc06132e0))
* update tests ([8f18107](https://github.com/NetDocLab/netdoc-sdk/commit/8f18107525363cf7075239017c92aa25978f6646))

## [0.7.7](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.6...v0.7.7) (2026-12-13)


### Bug Fixes

* **deps:** bump the security group across 1 directory with 3 updates ([f80a9e5](https://github.com/NetDocLab/netdoc-sdk/commit/f80a9e5cbb550bda7891d8b3c0564642e66b3d3e))
* **deps:** bump the security group across 1 directory with 3 updates ([be9eb70](https://github.com/NetDocLab/netdoc-sdk/commit/be9eb70c6a629d3c0956a6f98d1af28dca0ef137))

## [0.7.6](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.5...v0.7.6) (2026-12-11)


### Bug Fixes

* remove httpx ([6bb0479](https://github.com/NetDocLab/netdoc-sdk/commit/6bb047956e5f37c73747371bd1c2d8eb11495030))
* remove httpx ([6a57d4d](https://github.com/NetDocLab/netdoc-sdk/commit/6a57d4d97c17d2a5f3fb07bc880818d13a7b0175))
* update respx ([cd6b6e1](https://github.com/NetDocLab/netdoc-sdk/commit/cd6b6e11654e5c1ba54314bba303700e9375bfe3))

## [0.7.5](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.4...v0.7.5) (2026-12-09)


### Bug Fixes

* update dependencies ([f98e2c6](https://github.com/NetDocLab/netdoc-sdk/commit/f98e2c6b2e4d2dcb3fe45250a8a1bbb1de2ca0ef))
* update dependencies ([e4f0504](https://github.com/NetDocLab/netdoc-sdk/commit/e4f05046229b9b31a684adbbd25a962e23faedbb))

## [0.7.4](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.3...v0.7.4) (2026-12-08)


### Bug Fixes

* fixed ci actions order ([ae51d21](https://github.com/NetDocLab/netdoc-sdk/commit/ae51d21619f4092cf89fb183e36a3bb01c114305))
* removed incompatible UTF-8 char and re-generated files ([220b1aa](https://github.com/NetDocLab/netdoc-sdk/commit/220b1aab4c9e60bc22cc09f16943d8ef345c26ac))
* removed incompatible UTF-8 char and re-generated files ([d4b34bc](https://github.com/NetDocLab/netdoc-sdk/commit/d4b34bc57a4ad08fd4206262be0d30b0ee3c1cac))
* update dependabot config ([127b03e](https://github.com/NetDocLab/netdoc-sdk/commit/127b03e9cc1e5b888eb4f2eb9f48a8777a62df5e))
* updated ci pipeline ([c4f1152](https://github.com/NetDocLab/netdoc-sdk/commit/c4f1152947232745744ca5535e4aa67febeae548))
* updated models ([c756e23](https://github.com/NetDocLab/netdoc-sdk/commit/c756e237ba308eada75eec8452d999e34c0fae0c))
* updated tests ([3fb12f0](https://github.com/NetDocLab/netdoc-sdk/commit/3fb12f0a9f40c9b9ff80456e29d27065d1ec4168))
* updated tests to reflect new Site structure ([04da740](https://github.com/NetDocLab/netdoc-sdk/commit/04da7402c8c9a1494cf8ee64c97ec326f35e3131))

## [0.7.3](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.2...v0.7.3) (2026-10-11)


### Bug Fixes

* handle 202 ([29b00bf](https://github.com/NetDocLab/netdoc-sdk/commit/29b00bff1b77782124658f5c6cb6b186ec3289a9))
* update API ([6aac991](https://github.com/NetDocLab/netdoc-sdk/commit/6aac991222b4d9027d60971aceaf4b3716969cee))

## [0.7.2](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.1...v0.7.2) (2026-08-17)


### Bug Fixes

* update sdk from openapi ([0c9a33a](https://github.com/NetDocLab/netdoc-sdk/commit/0c9a33a460e043a0861fcb82794cc17eedf23205))

## [0.7.1](https://github.com/NetDocLab/netdoc-sdk/compare/v0.7.0...v0.7.1) (2026-07-31)


### Bug Fixes

* update SDK from openapi ([977a77b](https://github.com/NetDocLab/netdoc-sdk/commit/977a77bc924c35dd4ee8eee0f7074736b3cc28f5))

## [0.7.0](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.10...v0.7.0) (2026-07-27)


### Bug Fixes

* linting ([593dbd6](https://github.com/NetDocLab/netdoc-sdk/commit/593dbd69add1073f5818f2fe13c172a8b0953ba6))
* update SDK to support scan ([a358d04](https://github.com/NetDocLab/netdoc-sdk/commit/a358d04c34c0345acb05f6f74edd782a6c6010c7))

## [0.6.10](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.9...v0.6.10) (2026-07-22)


### Bug Fixes

* update SDK from openapi ([08de833](https://github.com/NetDocLab/netdoc-sdk/commit/08de833e578d2b8fa93286cde81cf10790b79989))

## [0.6.9](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.8...v0.6.9) (2026-07-19)


### Bug Fixes

* update sdk from openapi ([b30638e](https://github.com/NetDocLab/netdoc-sdk/commit/b30638e0438320d8da1bdd9ab7b59f41590f8745))

## [0.6.8](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.7...v0.6.8) (2026-07-17)


### Bug Fixes

* update api ([49a51ff](https://github.com/NetDocLab/netdoc-sdk/commit/49a51fffa8cad33dc4a59ec2da88bf6d482dc64d))
* update openapi ([05494cd](https://github.com/NetDocLab/netdoc-sdk/commit/05494cdb7933c30b5dcb6e164920358774f25ea2))

## [0.6.7](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.6...v0.6.7) (2026-07-10)


### Bug Fixes

* support disable cert validation ([3adeae2](https://github.com/NetDocLab/netdoc-sdk/commit/3adeae2365f1c0c188613881087c556d5b979883))

## [0.6.6](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.5...v0.6.6) (2026-07-08)


### Bug Fixes

* linting ([9a775bc](https://github.com/NetDocLab/netdoc-sdk/commit/9a775bc1b1f8b1fc3ef0a445a808a578e01872f6))
* update API and tests ([6b0cd28](https://github.com/NetDocLab/netdoc-sdk/commit/6b0cd28a21ff506daadc839b0d41b33279c67ec3))


### Documentation

* adjust comment ([73ae391](https://github.com/NetDocLab/netdoc-sdk/commit/73ae391adcf4125744811372543bd43abee84df0))

## [0.6.5](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.4...v0.6.5) (2026-07-05)


### Bug Fixes

* get rid of log_messages ([006facf](https://github.com/NetDocLab/netdoc-sdk/commit/006facfb62b232677604ab16d9548b75e7aa1ef3))

## [0.6.4](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.3...v0.6.4) (2026-07-04)


### Bug Fixes

* update models for collector task logs ([5965d80](https://github.com/NetDocLab/netdoc-sdk/commit/5965d80bb4f10ee2dad15e046f76906bd4a95967))

## [0.6.3](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.2...v0.6.3) (2026-07-04)


### Bug Fixes

* improve ci/cd ([cb89c2c](https://github.com/NetDocLab/netdoc-sdk/commit/cb89c2cd658b8ffd35c3cab46ae57a1ee6a93e82))
* improve ci/cd ([3b07b02](https://github.com/NetDocLab/netdoc-sdk/commit/3b07b023c1afffd70add6d1e0993b5abfce16800))

## [0.6.2](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.1...v0.6.2) (2026-07-04)


### Bug Fixes

* support logs while pushing devices ([76c398c](https://github.com/NetDocLab/netdoc-sdk/commit/76c398c02827dc33fdfe7348555e69e36a521be2))

## [0.6.1](https://github.com/NetDocLab/netdoc-sdk/compare/v0.6.0...v0.6.1) (2026-07-03)


### Bug Fixes

* support return of 204 and 200 on the same endpoint ([734a367](https://github.com/NetDocLab/netdoc-sdk/commit/734a3675caf91a4136f1f5b759beed6966a474c3))

## [0.6.0](https://github.com/NetDocLab/netdoc-sdk/compare/v0.5.0...v0.6.0) (2026-07-02)


### Bug Fixes

* improve endpoint names ([1b15594](https://github.com/NetDocLab/netdoc-sdk/commit/1b155940e19fd56e3ab9d4d2417c6185d499bfca))
* update API and tests (fix Enums) ([2c28cd6](https://github.com/NetDocLab/netdoc-sdk/commit/2c28cd650e05e30bf9ba662e639de61092789960))

## [0.5.0](https://github.com/NetDocLab/netdoc-sdk/compare/v0.4.1...v0.5.0) (2026-07-01)


### Bug Fixes

* change logic for strict parameter validation ([3cc4aa2](https://github.com/NetDocLab/netdoc-sdk/commit/3cc4aa2e2bb724b7fceba4f9dd15ead7f8f9bae4))
* fix icon field on canonical device ([03b7513](https://github.com/NetDocLab/netdoc-sdk/commit/03b751309162d2ae0dc8a1b5edfacf04cb5641d6))

## [0.4.1](https://github.com/NetDocLab/netdoc-sdk/compare/v0.4.0...v0.4.1) (2026-06-20)


### Bug Fixes

* fix expected status codes ([9a26e9e](https://github.com/NetDocLab/netdoc-sdk/commit/9a26e9ebb70b16cce2bf816b7bcb1289edfc55ea))
* manage multiple status code on job claim ([29c45eb](https://github.com/NetDocLab/netdoc-sdk/commit/29c45eb8c0fcea36b5f6b85fe73309d5431a85ac))
* manage multiple status codes on job claim ([dc073a9](https://github.com/NetDocLab/netdoc-sdk/commit/dc073a96f9955cfd1450d7e21feb6e19041d406b))

## [0.4.0](https://github.com/NetDocLab/netdoc-sdk/compare/v0.3.1...v0.4.0) (2026-06-20)


### Bug Fixes

* trigger tests ([f8dae81](https://github.com/NetDocLab/netdoc-sdk/commit/f8dae8121f8dd5f4fe45a79db146ac8a03a16c90))

## [0.3.1](https://github.com/NetDocLab/netdoc-sdk/compare/v0.3.0...v0.3.1) (2026-06-10)


### Bug Fixes

* allow snapshot_id to be optional in DiscoveryRunList ([ff567ad](https://github.com/NetDocLab/netdoc-sdk/commit/ff567adf23eca5117b90da599806a0802f126ab8))
* update sdk for parsed output ([85ae85a](https://github.com/NetDocLab/netdoc-sdk/commit/85ae85a0f52da99dc61bec5598cb5b3c0ae756b4))

## [0.3.0](https://github.com/NetDocLab/netdoc-sdk/compare/v0.2.5...v0.3.0) (2026-06-09)


### Bug Fixes

* intercept 429 and retry ([06c2e59](https://github.com/NetDocLab/netdoc-sdk/commit/06c2e590203cee937247b0bbc068c4ff165c053e))

## [0.2.5](https://github.com/NetDocLab/netdoc-sdk/compare/v0.2.4...v0.2.5) (2026-06-01)


### Bug Fixes

* add parsed_output_count on DiscoveryRun model ([d808f17](https://github.com/NetDocLab/netdoc-sdk/commit/d808f1732b445a47babf1a2af5d5e9c85bc1c1f8))

## [0.2.4](https://github.com/NetDocLab/netdoc-sdk/compare/v0.2.3...v0.2.4) (2026-05-30)


### Bug Fixes

* add content-type to post/put/patch methods / fix tests on collector ([a3d99d4](https://github.com/NetDocLab/netdoc-sdk/commit/a3d99d460486ff45d34496be15a013583ed6295c))

## [0.2.3](https://github.com/NetDocLab/netdoc-sdk/compare/v0.2.2...v0.2.3) (2026-05-29)


### Bug Fixes

* remove metadata field and fix tests ([906f070](https://github.com/NetDocLab/netdoc-sdk/commit/906f070563397ac04148b9ec600f8e303a4063fd))
* remove metadata from tests + improve exceptions ([36fe348](https://github.com/NetDocLab/netdoc-sdk/commit/36fe348dcc804bdf5f9676945f04f48576b777c6))
