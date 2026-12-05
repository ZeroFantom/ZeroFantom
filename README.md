<div align="center">

# Дмитрий · ZeroFantom

**Разработчик C# и .NET. Инфраструктура компьютерных площадок, настольные приложения и инструменты для операторов.**

[Портфолио](https://orchestra.isdarkline.ru/developer) · [Студия DarkLie-Zero](https://github.com/DarkLie-Zero) · [Команда CodeTheCats](https://github.com/CodeTheCatsHack)

</div>

## Что я разрабатываю

В компьютерном клубе администратору важно быстро понять, у какого ПК пропала связь, какой профиль на нём действует и прошло ли обновление. Из этой задачи вырос **MysticEgo**. Я проектирую серверные API, агент рабочей станции, веб-панели и настольные клиенты. Основал студию DarkLie-Zero и участвую в командных хакатонных проектах CodeTheCats.

[![Панель Orchestra в MysticEgo](https://raw.githubusercontent.com/ZeroFantom/MysticEgo/main/frontend/scripts/social-art/orchestra.png)](https://github.com/ZeroFantom/MysticEgo)

| Задача | Как устроено в MysticEgo |
| --- | --- |
| Увидеть состояние площадки | Agent сообщает о станции, Local объединяет машины площадки, Global связывает площадки. В Orchestra оператор видит состояние системы и ход обслуживания. |
| Развернуть и обновить клиенты | CloudDesk сопровождает установку. Для Agent, Local и Audit есть настольные приложения под Windows и Linux. Поддерживаемые пакеты публикуются вместе с выпуском. |
| Подключить ассистента к реальным действиям | Сопоставляю REST и MCP с правами пользователя. Для событий проверяю SignalR, Long Polling и восстановление после потери связи. |
| Связать устройства и личное пространство | Audit объединяет профиль, коллектив и ассистента. Развиваю работу с локальными моделями, VRM и Android-клиентом. |

Сейчас готовлю платформу для **Ether and Chaos**. В приоритете приёмка развёртывания с чистой машины, восстановление после сбоя и сквозные проверки на физических клиентах.

[Исходный код и запуск](https://github.com/ZeroFantom/MysticEgo) · [Карта компонентов](https://github.com/ZeroFantom/MysticEgo/blob/main/docs/project-map.md) · [Дорожная карта](https://github.com/ZeroFantom/MysticEgo/blob/main/docs/development-roadmap.md) · [Готовые сборки](https://github.com/ZeroFantom/MysticEgo/releases)

## Командные проекты и открытый код

| Проект | Мой вклад и контекст |
| --- | --- |
| [Topaz](https://github.com/CodeTheCatsHack/Topaz) | Руководил командой и разрабатывал клиентскую и серверную части прототипа для обработки измерений мобильной связи. C#, Blazor, Excel, EF Core, Docker. |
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

[Условия использования материалов профиля](LICENSE.md)
