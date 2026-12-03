# Official files fetched for Band Atlas

Fetched by `.github/workflows/fetch-official.yml` from the addresses in `manifest.json`. Raw files: release `official-data`.

| id | country | what | last result | fetched | file date |
|---|---|---|---|---|---|
| `fr-anfr-5w` | FR | Installations radioélectriques de plus de 5 watts, whole country (monthly ZIPs: stations, transmitters with their system such as '5G NR 3500', operators); summarised by tools/parse_anfr.py | ok | 2026-11-16 |  |
| `uk-ofcom-cn2025` | GB | Connected Nations 2025 data downloads: the mobile coverage files linked from the page | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-03 |  |
| `eu-eco-report03` | EU | ECO Report 03, the licensing of mobile bands in CEPT (PDF; a new edition changes the checksum) | ok | 2026-11-16 | Mon, 24 Aug 2026 13:05:35 GMT |
| `us-fcc-nbm-probe` | US | National Broadband Map: probe only (the data download needs choosing a provider; this records whether the listing answers) | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-03 |  |
| `uk-ofcom-alloc-2024` | GB | Frequency allocations: mobile and wireless broadband below 5 GHz, June 2024 (PDF; who holds which block, band by band) - for the spectrum chart | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-03 |  |
| `uk-ofcom-alloc-latest` | GB | The newest "Frequency allocations: mobile and wireless broadband below 5 GHz" PDF linked from Ofcom's below-5 GHz page | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-03 |  |
| `de-bnetza-spectrum-overview` | DE | Übersicht Mobilfunkspektrum nach der Auktion 2019 (700 MHz to 3.6 GHz, who holds which block; marked valid to 31.12.2025 - the 800/1800/2600 MHz assignments were then extended, decisions of 13 June 2025) | ok | 2026-12-03 | Thu, 03 Dec 2026 14:00:42 GMT |
| `lu-cadastre-5g700` | LU | Cadastre hertzien: 5G 700 MHz base stations >= 50 W (OGC API Features, GeoJSON) - which operators run 5G at 700 MHz | ok | 2026-12-03 |  |
| `at-rtr-tk-frequenzbuch` | AT | tk_frequenzbuch: every mobile frequency range assigned by the TKK - holder, band, FDD downlink/uplink edges in Hz, start and expiry, coverage, tradable (ECC/EFIS structure; free work under section 7 UrhG, no restriction on use). - first the list of tables of the RTR open-data API (the 2016 table address now answers 404). For the Austria spectrum chart (P2 third batch). | ok | 2026-12-03 |  |
| `at-rtr-tk-frequenzen` | AT | Second candidate table name in the RTR open-data API list (tk_frequenzen) for the assigned mobile frequencies. | ok | 2026-12-03 |  |
| `ie-comreg-23-06` | IE | Multi Band Spectrum Award, Final Assignment Plan (ComReg 23/06, 12 Jan 2023): who holds which 700 MHz, 2.1 GHz, 2.3 GHz and 2.6 GHz blocks - for the Ireland spectrum chart (the ECO entry lists old and new 2.1 GHz assignments together). | failed: HTTPError: HTTP Error 999: No Hacking | 2026-12-03 |  |
| `itu-e212-mnc-2023` | INT | List of Mobile Network Codes (MNC) for the international identification plan, annex to ITU Operational Bulletin No. 1280 (position on 15 November 2023): MCC + MNC per network, by country | ok | 2026-12-03 | Tue, 14 Nov 2023 13:28:01 GMT |
| `jp-mic-r8-riyou` | JP | 令和8年度 携帯電話及び全国BWAに係る電波の利用状況調査の結果 (October 2026): p.6 移動通信システム用周波数の割当状況 (assignments per operator and band) | ok | 2026-12-03 | Fri, 30 Oct 2026 05:18:18 GMT |
