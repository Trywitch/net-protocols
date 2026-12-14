# Protocol Explorer: база знаний о сетевых протоколах

**Полная версия** — все 39 протоколов, 231 шаг и 557 строк пакетных обменов.

Структурированный конспект интерактивного сайта [Protocol Explorer](https://protocol-explorer-alpha.vercel.app/): папки, связанные Markdown-страницы, таблицы, глоссарий и Mermaid-схемы.

> **Главная идея проекта:** показать не отдельные определения, а то, как протоколы складываются в цепочку — от кадра Ethernet до HTTPS-запроса и обратно.

![Главный экран Protocol Explorer](_raw/screenshots/01-main.png)

*Исходный интерактивный сайт: выбор протокола, уровень OSI, обзор и поток пакетов.*

## Оглавление

- [Как устроен проект](#как-устроен-проект)
- [Карта связей протоколов](#карта-связей-протоколов)
- [Маршруты изучения](#маршруты-изучения)
- [Разделы](#разделы)
- [Справочники](#справочники)
- [Полнота и источники](#полнота-и-источники)

## Как устроен проект

Материал сайта разложен по девяти тематическим папкам. Внутри каждой папки — страницы протоколов по единой схеме:

1. **Что это и зачем** — краткое объяснение из обзора протокола.
2. **Ключевые факты** — уровень OSI, порт, транспорт, RFC.
3. **Как это работает** — все шаги урока с подробностями и параметрами.
4. **Поток пакетов** — таблица реального обмена из симуляции.
5. **Связи** — ссылки на протоколы, с которыми он работает.
6. **Что запомнить** — главные выводы.

Сырой текст, который был спарсен с сайта, лежит в [`_raw/`](_raw/README.md): там же описаны метод сбора и покрытие.

## Карта связей протоколов

Схема показывает основные зависимости: приложение опирается на транспорт, транспорт — на сетевой уровень, а безопасность встраивается между ними.

```mermaid
flowchart TB
  subgraph APP["Приложения и сервисы"]
    HTTP["HTTP"]
    HTTPS["HTTPS"]
    WS["WebSocket"]
    WRTC["WebRTC"]
    DNS["DNS"]
    SMTP["SMTP"]
    IMAP["IMAP"]
    FTP["FTP"]
    PROXY["HTTP Proxy"]
  end
  subgraph SEC["Безопасность"]
    TLS["TLS/SSL"]
    SSH["SSH"]
    WG["WireGuard"]
    IPSEC["IPsec"]
    WPA3["WPA3"]
  end
  subgraph TRANS["Транспортный уровень"]
    TCP["TCP"]
    UDP["UDP"]
    QUIC["QUIC"]
  end
  subgraph NET["Сетевой уровень"]
    IP["IP"]
    IPV6["IPv6"]
    BGP["BGP"]
    ICMP["ICMP"]
  end
  subgraph LINK["Канальный уровень"]
    ETH["Ethernet"]
    WIFI["Wi-Fi"]
    PPPOE["PPPoE"]
  end

  HTTP --> TCP
  HTTPS --> HTTP
  HTTPS --> TLS
  TLS --> TCP
  WS --> HTTP
  WS --> TCP
  WRTC --> UDP
  WRTC --> TLS
  SMTP --> TCP
  IMAP --> TCP
  FTP --> TCP
  PROXY --> HTTP
  PROXY --> HTTPS
  DNS --> UDP
  DNS --> TCP
  QUIC --> UDP
  QUIC -.->|"встроен"| TLS
  QUIC -->|"HTTP/3"| HTTP
  HTTP -->|"резолвит"| DNS
  HTTPS -->|"резолвит"| DNS
  SSH --> TCP
  WG --> UDP
  IPSEC --> IP
  WPA3 -.->|"защищает"| WIFI
  TCP --> IP
  UDP --> IP
  BGP --> TCP
  ICMP --> IP
  IPV6 --> IP
  IP --> ETH
  IP --> WIFI
  PPPOE --> ETH
  IP -.->|"поверх PPP"| PPPOE
```

Подробная схема со всеми 39 протоколами и подписями связей: [`MAP.md`](MAP.md). Полный путь одного HTTPS-запроса: [«Путь запроса»](01-osnovy/02-put-zaprosa.md).

## Маршруты изучения

**Новичку — «как открывается сайт»:**
[OSI](01-osnovy/01-osi.md) → [путь запроса](01-osnovy/02-put-zaprosa.md) → [IP](02-infrastruktura/ip.md) → [TCP](03-transport/tcp.md) → [DNS](05-imena/dns.md) → [HTTP](04-veb/http.md) → [HTTPS](04-veb/https.md).

**Веб-разработчику:** [HTTP](04-veb/http.md) → [HTTPS](04-veb/https.md) → [TLS](07-bezopasnost/tls.md) → [DNS](05-imena/dns.md) → [WebSocket](04-veb/websocket.md) → [QUIC](03-transport/quic.md) → [прокси](08-proksi/README.md).

**Безопаснику:** [TLS](07-bezopasnost/tls.md) → [SSH](07-bezopasnost/ssh.md) → [WPA3](07-bezopasnost/wpa3.md) → [RADIUS](07-bezopasnost/radius.md) → [WireGuard](07-bezopasnost/wireguard.md) → [IPsec](07-bezopasnost/ipsec.md) → [DNSSEC](05-imena/dnssec.md).

**Сетевику:** [Ethernet](02-infrastruktura/ethernet.md) → [Wi-Fi](02-infrastruktura/wifi.md) → [IP](02-infrastruktura/ip.md) → [IPv6](02-infrastruktura/ipv6.md) → [BGP](02-infrastruktura/bgp.md) → [ICMP](02-infrastruktura/icmp.md) → [TCP](03-transport/tcp.md) / [UDP](03-transport/udp.md).

## Разделы

- **[Основы](01-osnovy/README.md)** — модель OSI, инкапсуляция, полный путь запроса и карта сети.  
  OSI, путь запроса, сетевая карта
- **[Инфраструктура сети](02-infrastruktura/README.md)** — Адресация, маршрутизация, канальный уровень и базовая настройка узлов. Эти протоколы делают сеть пригодной для работы приложений: выдают адреса, находят соседей, передают пакеты между сетями и синхронизируют время.  
  IP, BGP, IPv6, DHCP, ICMP, IGMP, NTP, Ethernet, PPPoE, Wi-Fi, Captive Portal
- **[Транспортный уровень](03-transport/README.md)** — Как данные попадают от процесса к процессу: надёжный поток TCP, быстрые датаграммы UDP и QUIC, который объединяет транспорт с шифрованием TLS 1.3.  
  QUIC, TCP, UDP
- **[Веб и приложения реального времени](04-veb/README.md)** — Протоколы, с которыми чаще всего встречается пользователь: HTTP и HTTPS, двусторонние WebSocket, видеозвонки WebRTC, телефония SIP и стриминг RTSP/RTMP.  
  HTTP, HTTPS, WebSocket, WebRTC, SIP, RTSP, RTMP
- **[Имена и DNS](05-imena/README.md)** — DNS превращает имена в адреса. Здесь же — два способа сделать его безопаснее: DNS over HTTPS для приватности и DNSSEC для проверки подлинности ответов.  
  DNS, DNS over HTTPS, DNSSEC
- **[Почта и файлы](06-pochta-fayly/README.md)** — Отправка письма, доступ к ящику с нескольких устройств, передача файлов и общие папки Windows.  
  SMTP, POP3, IMAP, FTP, SMB
- **[Безопасность и VPN](07-bezopasnost/README.md)** — Шифрование канала, аутентификация сторон и защищённые туннели: TLS, SSH, WPA3, RADIUS, WireGuard и IPsec.  
  WPA3, RADIUS, SSH, TLS/SSL, WireGuard, IPsec
- **[Прокси](08-proksi/README.md)** — Посредники между клиентом и сервером: прямой HTTP-прокси, универсальный SOCKS5 и обратный прокси, который принимает трафик на себя.  
  HTTP Proxy, SOCKS5, Reverse Proxy
- **[Промышленные сети (OT)](09-promyshlennost/README.md)** — Modbus — пример протокола, который живёт вне привычного веба и управляет физическим оборудованием.  
  Modbus

## Справочники

- [Все 39 протоколов](10-spravochnik/vse-protokoly.md) — сводная таблица.
- [Глоссарий](10-spravochnik/glossary.md) — термины от OSI до Modbus.
- [Порты и RFC](10-spravochnik/ports.md) — быстрая шпаргалка.
- [Карта связей](MAP.md) — подробная Mermaid-схема зависимостей.
- [Сырые данные](_raw/README.md) — что и как было спарсено.

## Полнота и источники

- Сайт: [protocol-explorer-alpha.vercel.app](https://protocol-explorer-alpha.vercel.app/), русская версия.
- Протоколов: **39 из 39**.
- Шагов уроков: **231** — все открыты и сохранены.
- Строк пакетных обменов: **557**.
- Ошибок парсинга: **0**. Подробности и ограничения — в [`_raw/README.md`](_raw/README.md).

Материал сайта переведён на русский авторами Protocol Explorer; в проекте сохранены формулировки шагов, а структура, связи, таблицы и выводы собраны заново. Проект учебный и не заменяет RFC.

---

Источник: [Protocol Explorer](https://protocol-explorer-alpha.vercel.app/) · дизайн: Dilum Sanjaya · сбор и структурирование: 13.12.2026.
