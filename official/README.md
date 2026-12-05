# Official files fetched for Band Atlas

Fetched by `.github/workflows/fetch-official.yml` from the addresses in `manifest.json`. Raw files: release `official-data`.

| id | country | what | last result | fetched | file date |
|---|---|---|---|---|---|
| `fr-anfr-5w` | FR | Installations radioélectriques de plus de 5 watts, whole country (monthly ZIPs: stations, transmitters with their system such as '5G NR 3500', operators); summarised by tools/parse_anfr.py | ok | 2026-11-16 |  |
| `uk-ofcom-cn2025` | GB | Connected Nations 2025 data downloads: the mobile coverage files linked from the page | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-05 |  |
| `eu-eco-report03` | EU | ECO Report 03, the licensing of mobile bands in CEPT (PDF; a new edition changes the checksum) | ok | 2026-11-16 | Mon, 24 Aug 2026 13:05:35 GMT |
| `us-fcc-nbm-probe` | US | National Broadband Map: probe only (the data download needs choosing a provider; this records whether the listing answers) | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-05 |  |
| `uk-ofcom-alloc-2024` | GB | Frequency allocations: mobile and wireless broadband below 5 GHz, June 2024 (PDF; who holds which block, band by band) - for the spectrum chart | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-05 |  |
| `uk-ofcom-alloc-latest` | GB | The newest "Frequency allocations: mobile and wireless broadband below 5 GHz" PDF linked from Ofcom's below-5 GHz page | failed: HTTPError: HTTP Error 403: Forbidden | 2026-12-05 |  |
| `de-bnetza-spectrum-overview` | DE | Übersicht Mobilfunkspektrum nach der Auktion 2019 (700 MHz to 3.6 GHz, who holds which block; marked valid to 31.12.2025 - the 800/1800/2600 MHz assignments were then extended, decisions of 13 June 2025) | ok | 2026-12-03 | Thu, 03 Dec 2026 14:00:42 GMT |
| `lu-cadastre-5g700` | LU | Cadastre hertzien: 5G 700 MHz base stations >= 50 W (OGC API Features, GeoJSON) - which operators run 5G at 700 MHz | ok | 2026-12-03 |  |
| `at-rtr-tk-frequenzbuch` | AT | tk_frequenzbuch: every mobile frequency range assigned by the TKK - holder, band, FDD downlink/uplink edges in Hz, start and expiry, coverage, tradable (ECC/EFIS structure; free work under section 7 UrhG, no restriction on use). - first the list of tables of the RTR open-data API (the 2016 table address now answers 404). For the Austria spectrum chart (P2 third batch). | ok | 2026-12-03 |  |
| `at-rtr-tk-frequenzen` | AT | Second candidate table name in the RTR open-data API list (tk_frequenzen) for the assigned mobile frequencies. | ok | 2026-12-03 |  |
| `ie-comreg-23-06` | IE | Multi Band Spectrum Award, Final Assignment Plan (ComReg 23/06, 12 Jan 2023): who holds which 700 MHz, 2.1 GHz, 2.3 GHz and 2.6 GHz blocks - for the Ireland spectrum chart (the ECO entry lists old and new 2.1 GHz assignments together). | failed: HTTPError: HTTP Error 999: No Hacking | 2026-12-05 |  |
| `itu-e212-mnc-2023` | INT | List of Mobile Network Codes (MNC) for the international identification plan, annex to ITU Operational Bulletin No. 1280 (position on 15 November 2023): MCC + MNC per network, by country | ok | 2026-12-03 | Tue, 14 Nov 2023 13:28:01 GMT |
| `jp-mic-r8-riyou` | JP | 令和8年度 携帯電話及び全国BWAに係る電波の利用状況調査の結果 (October 2026): p.6 移動通信システム用周波数の割当状況 (assignments per operator and band) | ok | 2026-12-03 | Fri, 30 Oct 2026 05:18:18 GMT |
| `jp-kddi-toranomaki-2022-freq` | JP | 国内における周波数利用状況（移動通信）, as of 31 May 2022: every operator's FDD/TDD ranges in MHz, 700 MHz to 28 GHz | ok | 2026-12-04 | Tue, 13 Sep 2022 01:21:13 GMT |
| `jp-mic-2026-06-per-operator` | JP | 携帯電話事業者等の周波数帯ごとの利用状況 (June 2026): per operator, the assigned width in each band, base stations, coverage | ok | 2026-12-04 | Mon, 01 Jun 2026 08:00:09 GMT |
| `jp-mic-2023-700-rakuten` | JP | 700MHz帯における移動通信システムの普及のための特定基地局の開設計画の認定について (参考, Oct 2023): the 3 MHz x 2 assignment to Rakuten Mobile | ok | 2026-12-04 | Fri, 18 Oct 2024 00:52:35 GMT |
| `jp-mic-2024-49ghz` | JP | 4.9GHz帯における第５世代移動通信システムの普及のための特定基地局の開設計画の認定 (資料40-1, Dec 2024): SoftBank 4900-5000 MHz and the 3.6-4.1 GHz layout | ok | 2026-12-04 | Wed, 26 Mar 2025 00:58:36 GMT |
| `kr-msit-2024-mobile-assignments` | KR | 이동통신 사업자 주파수 할당현황 (2024. 06): band-by-band chart of the frequencies assigned to SKT, KT and LGU+ (800/900 MHz to 3.5 GHz) | ok | 2026-12-04 | Sat, 31 Aug 2024 14:30:12 GMT |
| `us-fcc-uls-market` | US | ULS weekly complete license data, market-based (auctioned) services: PCS, AWS, 600/700 MHz, WCS, 2.5 GHz, CBRS PAL, 3.45 GHz, C-band and others; licensee, market and block of every licence (for the US spectrum charts, owner 12-04: 按 FCC 执照库画各家的实际频块) | ok | 2026-12-05 | Sun, 29 Nov 2026 14:47:31 GMT |
| `us-fcc-uls-cell` | US | ULS weekly complete license data, Cellular service (850 MHz): licensee, CMA market and block A/B of every licence | ok | 2026-12-05 | Sun, 29 Nov 2026 14:49:37 GMT |
