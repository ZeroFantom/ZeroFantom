<div align="center">

# Дмитрий · ZeroFantom

**C# / .NET · распределённые системы · автоматизация рабочих станций**

Разрабатываю инструменты, которые связывают рабочие станции, локальные сети, серверы и персональных ассистентов. Основал студию **DarkLie-Zero** и участвую в командных проектах **CodeTheCats**.

[Портфолио](https://orchestra.isdarkline.ru/developer) · [DarkLie-Zero](https://github.com/DarkLie-Zero) · [CodeTheCats](https://github.com/CodeTheCatsHack)

</div>

## MysticEgo

[![Orchestra · MysticEgo](https://raw.githubusercontent.com/ZeroFantom/MysticEgo/main/frontend/scripts/social-art/orchestra.png)](https://github.com/ZeroFantom/MysticEgo)

MysticEgo вырос из задачи администрирования парка компьютеров в игровом клубе. Каждый Agent работает на отдельной станции, Local управляет площадкой, Global объединяет площадки, а Orchestra даёт центральный обзор и инструменты обслуживания. Параллельно развиваю личный клиент с ассистентом, VRM и интерфейсом игрового мира.

Сейчас готовлю платформу для Ether and Chaos. Для каждого сервиса сверяю REST и MCP с реально доступными операциями и правами пользователя. Для событий проверяю доставку через SignalR, восстановление соединения и Long Polling. До разработки игры планирую проверить развёртывание с чистой машины, восстановление после сбоя и работу VRM с локальным и облачным ИИ. [Задачи платформы](https://github.com/ZeroFantom/MysticEgo/issues/213)

| Направление | Что разрабатываю |
| --- | --- |
| Управление инфраструктурой | Реестр устройств, подключение станций, диагностика, журналирование и топология. |
| Desktop и автоматизация | Клиенты на Electron, обновление установщиков, разрешённые действия через MCP. |
| Безопасность и данные | Авторизация ASP.NET Core, роли, область действий, проверка SHA-256 артефактов, SQLite и PostgreSQL. |
| Личное пространство | Ассистенты с локальными моделями, VRM, чат и интерфейсы для веба и Android Preview. |

[Репозиторий](https://github.com/ZeroFantom/MysticEgo) · [Orchestra](https://orchestra.isdarkline.ru/) · [История релизов](https://github.com/ZeroFantom/MysticEgo/releases)

## Командные проекты и открытый код

| Проект | Мой вклад и контекст |
| --- | --- |
| [Topaz](https://github.com/CodeTheCatsHack/Topaz) | Руководил командой и участвовал в клиентской и серверной разработке в командном хакатон-проекте для обработки измерений мобильной связи. C#, Blazor, Excel, EF Core, Docker. |
| [Amber](https://github.com/CodeTheCatsHack/Amber) | Участие в командном хакатон-проекте по спутниковому мониторингу. ASP.NET Core, SignalR, орбитальные данные и карты. |
| [VkNet](https://github.com/vknet/vk/pull/1258) | Принятый вклад в .NET-библиотеку VK API. Согласовал параметры и перегрузки синхронного и асинхронного удаления сообщений. |
| [FileFinder-Lab](https://github.com/ZeroFantom/FileFinder-Lab) | Учебный проект поиска файлов и дубликатов на C#. |
| [Avalonia.GIF](https://github.com/ZeroFantom/Avalonia.GIF) | Экспериментальный форк библиотеки GIF для Avalonia. [Оригинал](https://github.com/AvaloniaUI/Avalonia.GIF) |

## Инженерный стек

- **Серверная разработка** – C#, .NET, ASP.NET Core, REST, SignalR, EF Core.
- **Данные и инфраструктура** – SQLite, PostgreSQL, Docker, systemd, SSH и GitHub Actions.
- **Клиенты** – TypeScript, React, Electron, Blazor, Windows и Linux.
- **Станции и периферия** – OpenRGB, Logitech G HUB SDK, проверка устройств, запись и воспроизведение разрешённых действий.

В работе начинаю с границ между компонентами и явных сценариев отказа. Для релизов важны воспроизводимая сборка, проверка обновления и журнал, по которому можно понять, что произошло на площадке.

<details>
<summary>GitHub · активность</summary>

![GitHub Metrics](./github-metrics.svg)

</details>

