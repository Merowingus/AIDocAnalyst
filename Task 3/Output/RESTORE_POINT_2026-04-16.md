# Контрольная точка Task 3 — 2026-04-16

Файл для **возврата к состоянию на дату снимка** после обновлений среды или диска `Z:\`.  
Содержит: зафиксированные решения, ссылки на артефакты в репозитории и **фактическое дерево** библиотеки на момент съёмки.

---

## Якоря в репозитории AIDocAnalyst

| Что | Путь |
|-----|------|
| Запрос и встроенное дерево (может отставать от `Z:\`) | `Task 3/Input/Request 3` |
| Таблица нарезок Auburn + пути | `Task 3/Output/created_files.md` |
| Анализ структуры библиотеки | `Task 3/Output/report.md` |
| Правила имён и папок (источник истины на диске) | `Z:\51. Control Panel Data Sheets\README - naming convention.txt` |

---

## Путь библиотеки

`Z:\51. Control Panel Data Sheets`

---

## Решения и правила (кратко)

1. **1. PLC:** порядок папок — **функциональный класс** → **производитель** → **линейка** (пример: `1. PLC\Controllers\Allen-Bradley\CompactLogix\`).
2. **Семейные datasheet (HMI):** если в PDF таблица вариантов одного префикса (2713P-*), имя файла с базой: `Allen_Bradley_2713P_PanelView_5310.pdf`.
3. **Автоматические выключатели:** уровень **характеристик (ЗАГЛАВНЫЕ буквы в метке)** → **производитель** → PDF. Примеры веток: `120V, 1P`, `24VDC, 1P`.
4. **Мульти-производитель:** пока один вендор в категории — PDF можно в корне категории; при появлении второго — подпапки по производителям и перенос всех файлов (пример: **Fuses** → `Gould Altech\`).
5. **Предохранители:** исходный комбинированный PDF разрезан на `Gould_Altech_CAFL4U_Fuse_Assembly.pdf` (держатели) и `Gould_Altech_FUSES.pdf` (вставки GSA/GDL и т.д.).
6. **Реорганизация новых типов по характеристикам:** сначала **план на согласование**, затем перенос (зафиксировано в README).

---

## RTB Rockwell (справочно для дозагрузки)

Официальные PDF: **5069-PC005** (Removable Terminal Blocks), **5069-TD001**, cutsheets с `configurator.rockwellautomation.com` для `5069-RTB18-SCREW`, `5069-RTB64-SCREW`.

---

## Снимок дерева `Z:\` на 2026-04-16

Ниже — вывод `find . -maxdepth 4` из корня библиотеки (фактическое состояние).  
**Расхождения с `Request 3` на эту дату:** на диске переименованы/перенесены часть разделов питания и защиты; в HMI может отсутствовать старый файл PanelView Plus 7; клеммы в `1. PLC` — имя файла `Allen_Bradley_1492_Terminal_Blocks.pdf`; папка БП — **`DC Power Supply units`**.

```
.
./0. Sample submittals
./0. Sample submittals/13660-002-B SCADA control panel Auburn LCP-B.pdf
./0. Sample submittals/13660-005-B SCADA control panel Winder LCP-W-TPS & LCP-W-lwps.pdf
./0. Sample submittals/5000 IO Modules
./0. Sample submittals/5000 IO Modules/5069-td001_-en-p.pdf
./0. Sample submittals/Douglasville, GA Dog River Reservoir (25-0021) - Field Equipment Submittal.pdf
./0. Sample submittals/Douglasville, GA Dog River Reservoir (25-0021) Panel Submittal.pdf
./1. PLC
./1. PLC/Controllers
./1. PLC/Controllers/Allen-Bradley
./1. PLC/Controllers/Allen-Bradley/CompactLogix
./1. PLC/Controllers/Allen-Bradley/ControlLogix
./1. PLC/Controllers/Schneider Electric
./1. PLC/Controllers/Siemens
./1. PLC/IO_Modules
./1. PLC/IO_Modules/Allen-Bradley
./1. PLC/IO_Modules/Allen-Bradley/Analog
./1. PLC/IO_Modules/Allen-Bradley/Digital
./1. PLC/IO_Modules/Allen-Bradley/Point
./1. PLC/IO_Modules/Schneider Electric
./1. PLC/IO_Modules/Schneider Electric/Analog
./1. PLC/IO_Modules/Schneider Electric/Digital
./1. PLC/IO_Modules/Siemens
./1. PLC/IO_Modules/Siemens/Analog
./1. PLC/IO_Modules/Siemens/Digital
./1. PLC/Terminal Blocks
./1. PLC/Terminal Blocks/Allen-Bradley
./1. PLC/Terminal Blocks/Allen-Bradley/Allen_Bradley_1492_Terminal_Blocks.pdf
./1. PLC/Terminal Blocks/Schneider Electric
./1. PLC/Terminal Blocks/Siemens
./2. HMI
./2. HMI/Allen-Bradley
./2. HMI/Allen-Bradley/Allen_Bradley_2713P_PanelView_5310.pdf
./3. Panel Enclosures
./3. Panel Enclosures/Free Standing
./3. Panel Enclosures/Free Standing/Hoffman
./3. Panel Enclosures/Free Standing/Saginaw
./3. Panel Enclosures/Wall mounted
./3. Panel Enclosures/Wall mounted/Saginaw
./3. Panel Enclosures/Wall mounted/Saginaw/Saginaw_SCE-36EL3016LP_EnviroLine_Single Door.pdf
./4. Panel components - power distribution
./4. Panel components - power distribution/Circuit Breakers
./4. Panel components - power distribution/Circuit Breakers/120V, 1P
./4. Panel components - power distribution/Circuit Breakers/120V, 1P/Phoenix Contact
./4. Panel components - power distribution/Circuit Breakers/120V, 1P/Phoenix Contact/Phoenix_Contact_TMC81C_Circuit_Breaker.pdf
./4. Panel components - power distribution/Circuit Breakers/24VDC, 1P
./4. Panel components - power distribution/Control relays
./4. Panel components - power distribution/DC Power Supply units
./4. Panel components - power distribution/DC Power Supply units/Phoenix_Contact_TRIO_Power_Supply.pdf
./4. Panel components - power distribution/Fuses
./4. Panel components - power distribution/Fuses/Gould Altech
./4. Panel components - power distribution/Fuses/Gould Altech/Gould_Altech_CAFL4U_Fuse_Assembly.pdf
./4. Panel components - power distribution/Fuses/Gould Altech/Gould_Altech_FUSES.pdf
./4. Panel components - power distribution/Receptacles
./4. Panel components - power distribution/Receptacles/Weidmueller_6720005430_DIN_Receptacle.pdf
./4. Panel components - power distribution/Surge protection
./4. Panel components - power distribution/Surge protection/Analog
./4. Panel components - power distribution/Surge protection/Analog/Phoenix_Contact_2906798_Analog_Surge.pdf
./4. Panel components - power distribution/Surge protection/Power
./4. Panel components - power distribution/Surge protection/Power/Phoenix_Contact_2907918_Surge_Protector.pdf
./4. Panel components - power distribution/UPS
./4. Panel components - power distribution/UPS/Eaton_9SX-1000_UPS.pdf
./5. Instruments
./5. Instruments/Analytical
./5. Instruments/Flow
./5. Instruments/Level
./5. Instruments/Lights
./5. Instruments/Lights/Super_Bright_LED_LBFAWW24_Panel_Light.pdf
./5. Instruments/Pressure
./5. Instruments/Temperature
./6. Networking
./6. Networking/Ethernet Switches
./6. Networking/Ethernet Switches/Allen_Bradley_1783-CMS10B_Stratix_Switch.pdf
./6. Networking/Fiber Components
./6. Networking/Fiber Components/Hirschmann_MIPP_Modular_Patch_Panel.pdf
./6. Networking/Media Converters
./6. Networking/PoE
./6. Networking/PoE/Ubiquiti_U-POE+_PoE_Injector.pdf
./6. Networking/Routers and Firewalls
./6. Networking/Wireless and Cellular
./README - naming convention.txt
```

**Углубление CompactLogix** (файлы на снимке): в `1. PLC/Controllers/Allen-Bradley/CompactLogix/` — `Allen_Bradley_5069-FPD_Field_Potential_Distributor.pdf`, `Allen_Bradley_5069-L306ER_CompactLogix_5380.pdf.bak`, `Allen_Bradley_5069-L306ER_CompactLogix_5380_PLC_Processor.pdf` (проверять листингом при восстановлении).

---

## Как использовать после обновления

1. Открыть этот файл и сравнить дерево с текущим `Z:\` (`find` или проводник).
2. При расхождениях — ориентироваться на **README** и на **этот снимок**, затем обновить `Request 3` / `created_files.md` под факт.
3. Репозиторий `AIDocAnalyst` без git: для «точки отката» скопируйте папку проекта или этот файл в архив с датой.

---

*Снимок подготовлен автоматически в сессии 2026-04-16.*
