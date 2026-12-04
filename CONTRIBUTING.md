# Contributing to Band Atlas · 参与共建

Band Atlas records which 4G/5G bands each mobile network uses, and rates IoT modules and devices against them. Every record names its sources and an evidence grade. You can help us find errors and keep up with change.

全球频段通记录每张移动网络在用的 4G/5G 频段，并据此判定物联网模组与设备能不能用。每条记录都写明来源和证据等级。欢迎帮我们发现错漏、跟上变化。

## What helps most · 最需要的

1. **Official documents** — an operator's spec or coverage page, a regulator's licence table or decision. These can confirm or correct a record on their own (grade A).
   **官方文件**：运营商的规格页、覆盖页，监管机构的执照表或决定。可以单独确认或更正一条记录（A 级）。
2. **Field measurements** — a screenshot of the band in a phone's engineering mode, or a drive-test / lab log (band, EARFCN, PCI, RSRP, date, approximate place). Several independent measurements (different days, different devices) count as grade-B support; they never lift a record to grade A on their own.
   **实测**：手机工程模式里的频段截图，或路测、实验室日志（频段、EARFCN、PCI、RSRP、日期、大致地点）。多次独立实测（不同日期、不同设备）算 B 级旁证，不能单独把记录升到 A 级。
3. **PSM / eDRX** — for LTE-M and NB-IoT networks: the timers your module requested (`AT+CPSMS`, `AT+CEDRXS`) and what the network granted (`AT+CEREG=4`, `AT+CEDRXRDP`), with country, network, technology and date.
   **PSM / eDRX**：LTE-M、NB-IoT 网络上，模组请求的定时器和网络实际批下的值，注明国家、网络、制式和日期。
4. **Corrections** — a verdict, an MCC-MNC code or a switch-off date that looks wrong. One sentence is enough; we look for the official source.
   **纠错**：判定、MCC-MNC 或退网日期不对，写一句话即可，我们去找官方来源。

The list of gaps we most want filled is on the live site: <https://www.aiotrf.com/en/ai/band-atlas/contribute/> · 中文：<https://www.aiotrf.com/ai/band-atlas/contribute/>

## How to send it · 怎么提交

- **On the site** — the form on the contribution page (no account needed). 网站共建页的表单，不用注册。
- **Here on GitHub** — open an issue with one of the templates. 在 GitHub 用模板提 issue。
- **Pull requests** — the files in `data/` are generated from the live site every morning, so please do not edit them directly; describe the change in an issue (with the source) and we apply it at the source. `data/` 下的文件每天从网站自动同步，请不要直接改；在 issue 里写明改什么、依据什么，我们在源头改。

## Privacy · 隐私

Hide phone numbers, IMSI / IMEI and precise locations in screenshots and logs. Do not post anyone's personal data.
截图和日志里请遮住手机号、IMSI / IMEI 和精确位置。不要发布任何人的个人信息。

## Credit · 致谢

Accepted contributions are listed in the update log (<https://www.aiotrf.com/en/ai/band-atlas/updates/>), credited by the name you give if you agree.
被采纳的贡献写进更新记录，经你同意以你的称呼致谢。

Data licence: CC BY 4.0 — credit "Hyper Nexus · Band Atlas".
