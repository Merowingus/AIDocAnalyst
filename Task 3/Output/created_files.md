# Task 3 — список созданных / зафиксированных файлов

Дата обновления: 2026-04-14  
Источник нарезки: `Z:\51. Control Panel Data Sheets\0. Sample submittals\13660-002-B SCADA control panel Auburn LCP-B.pdf`  
Порядок: **позиции BOM сверху вниз** (клиентские титульные листы GCS в вырезки не входят).

---

## 1. Папка репозитория `Task 3/Output/`

| Файл | Назначение |
|------|------------|
| `report.md` | Отчёт по задаче 1: анализ структуры библиотеки |
| `report.docx` | Конвертация `report.md` в Word |
| `created_files.md` | Этот перечень |

---

## 2. Библиотека `Z:\51. Control Panel Data Sheets\` — нарезки из 13660-002-B

### 2.1. Уже было (тест, поз. 15)

| BOM | Файл | Папка |
|-----|------|--------|
| 15 | `Allen_Bradley_5069-L306ER_CompactLogix_5380_PLC_Processor.pdf` | `1. PLC\Controllers\Allen-Bradley\CompactLogix\` |
| — | `Allen_Bradley_5069-L306ER_CompactLogix_5380.pdf.bak` | там же (резерв 6 стр., опционально удалить) |

### 2.2. Добавлено по BOM (поз. 1–14, 16–29, 32–36)

Клиентские страницы вида «Quarry Water Supply… CONTROL PANEL EQUIPMENT» **не включались**; первые страницы вырезок — материал производителя (или URL datasheet Phoenix и т.д.).

| BOM | Часть | Файл | Папка | Стр. исходника (1-based) |
|-----|--------|------|--------|---------------------------|
| 1–3 | Шкаф / EnviroLine + door hardware (стр. 23) | `Saginaw_SCE-36EL3016LP_EnviroLine_enclosure.pdf` | `3. Panel Enclosures\Wall mounted\Saginaw\` | 19–23 |
| 4 | UPS | `Eaton_9SX-1000_UPS.pdf` | `4. Panel components - power distribution\` | 25–28 |
| 5 | SPD | `Phoenix_Contact_2907918_Surge_Protector.pdf` | `4. Panel components - power distribution\Monitoring and protection\` | 30–35 |
| 6–11 | Держатели / fuse blocks (CAFL4U, CSFL4U…) | `Gould_Altech_CAFL4U_Fuse_Assembly.pdf` | `4. Panel components - power distribution\Fuses\` | 49–50 |
| 27 (и прочие плавкие вставки) | Электронные / стеклянные предохранители GSA, GDL… | `Gould_Altech_FUSES.pdf` | `4. Panel components - power distribution\Fuses\` | 51 |
| 12–13 | Автоматы TMC | `Phoenix_Contact_TMC81C_Circuit_Breaker.pdf` | `4. Panel components - power distribution\Circuit Breakers\120V, 1P\Phoenix Contact\` | 37–44 |
| 14 | БП TRIO | `Phoenix_Contact_2903148_TRIO_Power_Supply.pdf` | `4. Panel components - power distribution\` | 53–57 |
| 16 | I/O AC | `Allen_Bradley_5069-IA16_Compact5000_AC_Input.pdf` | `1. PLC\IO_Modules\Allen-Bradley\Digital\` | 64–68 |
| 18 | HMI | `Allen_Bradley_2713P_PanelView_5310.pdf` | `2. HMI\Allen-Bradley\` | 82–84 |
| 19 | I/O аналог | `Allen_Bradley_5069-IF8_Compact5000_Analog_Input.pdf` | `1. PLC\IO_Modules\Allen-Bradley\Analog\` | 69–76 |
| 23 | Коммутатор Stratix | `Allen_Bradley_1783-CMS10B_Stratix_Switch.pdf` | `6. Networking\Ethernet Switches\` | 86–87, 90 (стр. 88–89 — PoE, отдельный файл; стр. 91–92 — Hirschmann MIPP, не Stratix) |
| (fiber) | Патч-панель MIPP | `Hirschmann_MIPP_Modular_Patch_Panel.pdf` | `6. Networking\Fiber Components\` | 91–92 |
| 25 | Аналоговый SPD | `Phoenix_Contact_2906798_Analog_Surge.pdf` | `5. Instruments\Other\` | 94–97 |
| 26 | PoE | `Ubiquiti_U-POE+_PoE_Injector.pdf` | `6. Networking\` | 88–89 |
| 28 | Подсветка | `Super_Bright_LED_LBFAWW24_Panel_Light.pdf` | `5. Instruments\Other\` | 102–104 |
| 29 | Розетка DIN | `Weidmueller_6720005430_DIN_Receptacle.pdf` | `4. Panel components - power distribution\` | 106–107 (модель по листу GCS п.105; в PDF каталожный ряд на п.107) |
| 32–36 (ядро) | Клеммы Bulletin 1492 | `Allen_Bradley_1492-J4_Terminal_Blocks.pdf` | `1. PLC\Terminal Blocks\Allen-Bradley\` | 99–100 |

### 2.3. Не вынесены отдельными PDF (по смыслу BOM)

| BOM | Позиции | Причина |
|-----|---------|---------|
| 17, 20, 24 | пустые строки | — |
| 21–22 | `5069-RTB18-SCREW`, `5069-RTB-64` | Отдельного блока datasheet в PDF нет: спецификации RTB входят в листы **5069-IA16** (стр. 66–67) и в комплект **5069-L306ER** (в т.ч. стр. 61 в полном Rockwell-блоке). |
| 30–31 | CUSTOM | Нет manufacturer cut sheet |
| 37 | Panduit wire duct | В пакете — преимущественно чертёжные листы (часть 3), не datasheet |
| — | `5069-FPD` стр. 77–80 | В **BOM Auburn нет** FPD; страницы между IF8 и HMI не нарезались, чтобы не выходить за состав заказа. |

### 2.4. Прочее (не из этой нарезки)

- `1. PLC\Controllers\Allen-Bradley\CompactLogix\Allen_Bradley_5069-FPD_Field_Potential_Distributor.pdf` — был в библиотеке ранее.
- `README - naming convention.txt` — правила имён и вырезок.

---

## 3. Примечания

- Имена без суффиксов проекта / `extract` — по текущему README.
- **Порядок физических страниц** в исходнике не совпадает с порядком BOM (например, автоматы перед предохранителями); **файлы созданы в логике BOM**, диапазоны страниц взяты по месту в PDF.
- При необходимости донарезать **1492-JG4 / EBJ3 / EAJ35 / 199-DR1** отдельно — проверить, есть ли в исходнике дополнительные листы Bulletin 1492 за пределами стр. 99–100.

---

*Дополняйте таблицу 2.2 при новых нарезках.*
