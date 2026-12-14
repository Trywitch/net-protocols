# Все 39 протоколов

Сводная таблица по материалам Protocol Explorer. Порядок совпадает с исходным списком сайта.

| № | Протокол | Группа | Раздел | Уровень OSI | Порт | Транспорт | RFC |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | [HTTP](../04-veb/http.md) | Приложения | [Веб и приложения реального времени](../04-veb/README.md) | Прикладной (уровень 7) | 80 (HTTPS: 443) | TCP | RFC 9110, RFC 9112 |
| 2 | [HTTPS](../04-veb/https.md) | Безопасность | [Веб и приложения реального времени](../04-veb/README.md) | Прикладной (HTTP поверх TLS) | 443 | TCP | RFC 9110, RFC 8446 |
| 3 | [WebSocket](../04-veb/websocket.md) | Приложения | [Веб и приложения реального времени](../04-veb/README.md) | Прикладной (уровень 7) | 80 (ws://), 443 (wss://) | TCP | RFC 6455 |
| 4 | [WebRTC](../04-veb/webrtc.md) | Приложения | [Веб и приложения реального времени](../04-veb/README.md) | Прикладной (уровень 7) | — | UDP (SRTP) | W3C; RFC 8825 и другие |
| 5 | [SIP](../04-veb/sip.md) | Приложения | [Веб и приложения реального времени](../04-veb/README.md) | Прикладной (уровень 7) | UDP или TCP 5060 | UDP или TCP | RFC 3261 |
| 6 | [RTSP](../04-veb/rtsp.md) | Приложения | [Веб и приложения реального времени](../04-veb/README.md) | Прикладной (уровень 7) | TCP 554 | TCP (управление), UDP (медиа) | RFC 2326 (2.0: RFC 7826) |
| 7 | [RTMP](../04-veb/rtmp.md) | Приложения | [Веб и приложения реального времени](../04-veb/README.md) | Прикладной (уровень 7) | TCP 1935 | TCP | Спецификация Adobe (2012) |
| 8 | [QUIC](../03-transport/quic.md) | Основы | [Транспортный уровень](../03-transport/README.md) | Транспортный (уровень 4) | — | UDP, порт 443 | RFC 9000, RFC 9114 |
| 9 | [TCP](../03-transport/tcp.md) | Основы | [Транспортный уровень](../03-transport/README.md) | Транспортный (уровень 4) | — | — | RFC 9293 |
| 10 | [UDP](../03-transport/udp.md) | Основы | [Транспортный уровень](../03-transport/README.md) | Транспортный (уровень 4) | — | — | RFC 768 |
| 11 | [IP](../02-infrastruktura/ip.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Сетевой (уровень 3) | — | — | RFC 791, RFC 8200 (IPv6) |
| 12 | [BGP](../02-infrastruktura/bgp.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Прикладной (уровень 7) | TCP 179 | TCP | RFC 4271 |
| 13 | [IPv6](../02-infrastruktura/ipv6.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Сетевой (уровень 3) | — | — | RFC 8200, 4861, 4862 |
| 14 | [DNS](../05-imena/dns.md) | Приложения | [Имена и DNS](../05-imena/README.md) | Прикладной (уровень 7) | 53, UDP (TCP, если ответ большой) | UDP (TCP для больших ответов) | RFC 1034, RFC 1035 |
| 15 | [DNS over HTTPS](../05-imena/doh.md) | Безопасность | [Имена и DNS](../05-imena/README.md) | Прикладной (уровень 7) | 443 (HTTPS) | TCP (HTTPS) | RFC 8484 |
| 16 | [DNSSEC](../05-imena/dnssec.md) | Безопасность | [Имена и DNS](../05-imena/README.md) | Прикладной (уровень 7) | — | UDP/TCP | RFC 4033, 4034, 4035 |
| 17 | [DHCP](../02-infrastruktura/dhcp.md) | Приложения | [Инфраструктура сети](../02-infrastruktura/README.md) | Прикладной (уровень 7) | UDP 67 (сервер), 68 (клиент) | UDP | RFC 2131, RFC 2132 |
| 18 | [ICMP](../02-infrastruktura/icmp.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Сетевой (уровень 3) | — | IP (протокол 1) | RFC 792 (IPv6: RFC 4443) |
| 19 | [IGMP](../02-infrastruktura/igmp.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Сетевой (уровень 3) | — | IP-протокол 2 | RFC 2236 (v3: RFC 3376) |
| 20 | [NTP](../02-infrastruktura/ntp.md) | Приложения | [Инфраструктура сети](../02-infrastruktura/README.md) | Прикладной (уровень 7) | UDP 123 | UDP | RFC 5905 |
| 21 | [Ethernet](../02-infrastruktura/ethernet.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Канальный (уровень 2) | — | Ethernet | IEEE 802.3 |
| 22 | [PPPoE](../02-infrastruktura/pppoe.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Канальный (уровень 2) | — | Ethernet | RFC 2516, RFC 1661 |
| 23 | [Wi-Fi](../02-infrastruktura/wifi.md) | Основы | [Инфраструктура сети](../02-infrastruktura/README.md) | Канальный (уровень 2) | — | IEEE 802.11 | IEEE 802.11-2020 |
| 24 | [WPA3](../07-bezopasnost/wpa3.md) | Безопасность | [Безопасность и VPN](../07-bezopasnost/README.md) | Канальный (уровень 2) | — | — | IEEE 802.11-2020, RFC 7664 |
| 25 | [RADIUS](../07-bezopasnost/radius.md) | Безопасность | [Безопасность и VPN](../07-bezopasnost/README.md) | Канальный (уровень 2) | — | UDP | RFC 2865, 3579, 5216 |
| 26 | [Captive Portal](../02-infrastruktura/portal.md) | Приложения | [Инфраструктура сети](../02-infrastruktura/README.md) | — | — | HTTP (TCP) | RFC 8952 |
| 27 | [SMTP](../06-pochta-fayly/smtp.md) | Приложения | [Почта и файлы](../06-pochta-fayly/README.md) | Прикладной (уровень 7) | 465/587 отправка, 25 пересылка | TCP, обычно с TLS | RFC 5321, RFC 6409 |
| 28 | [POP3](../06-pochta-fayly/pop3.md) | Приложения | [Почта и файлы](../06-pochta-fayly/README.md) | Прикладной (уровень 7) | 995 (TLS), 110 (STLS) | TCP | RFC 1939 |
| 29 | [IMAP](../06-pochta-fayly/imap.md) | Приложения | [Почта и файлы](../06-pochta-fayly/README.md) | Прикладной (уровень 7) | 993 (TLS), 143 (STARTTLS) | TCP | RFC 9051, RFC 3501 |
| 30 | [FTP](../06-pochta-fayly/ftp.md) | Приложения | [Почта и файлы](../06-pochta-fayly/README.md) | Прикладной (уровень 7) | 21 управление, данные — разные | — | RFC 959 |
| 31 | [SMB](../06-pochta-fayly/smb.md) | Приложения | [Почта и файлы](../06-pochta-fayly/README.md) | Прикладной (уровень 7) | TCP 445 | TCP | MS-SMB2 (Microsoft) |
| 32 | [SSH](../07-bezopasnost/ssh.md) | Безопасность | [Безопасность и VPN](../07-bezopasnost/README.md) | Прикладной (уровень 7) | 22 | TCP | RFC 4251 – 4254 |
| 33 | [TLS/SSL](../07-bezopasnost/tls.md) | Безопасность | [Безопасность и VPN](../07-bezopasnost/README.md) | Между TCP и приложением | Порт приложения (443, 993 …) | TCP | — |
| 34 | [HTTP Proxy](../08-proksi/proxy.md) | Приложения | [Прокси](../08-proksi/README.md) | Прикладной (уровень 7) | 8080, 3128 | TCP | RFC 9110 (CONNECT: §9.3.6) |
| 35 | [SOCKS5](../08-proksi/socks.md) | Приложения | [Прокси](../08-proksi/README.md) | Сеансовый (уровень 5) | 1080 | TCP и UDP | RFC 1928, RFC 1929 |
| 36 | [Reverse Proxy](../08-proksi/reverse.md) | Приложения | [Прокси](../08-proksi/README.md) | Прикладной (уровень 7) | — | TCP | — |
| 37 | [WireGuard](../07-bezopasnost/wireguard.md) | Безопасность | [Безопасность и VPN](../07-bezopasnost/README.md) | Сетевой (уровень 3) | — | UDP (по умолчанию 51820) | Описание WireGuard (whitepaper) |
| 38 | [IPsec](../07-bezopasnost/ipsec.md) | Безопасность | [Безопасность и VPN](../07-bezopasnost/README.md) | Сетевой (уровень 3) | — | IP (ESP) | RFC 7296, RFC 4303 |
| 39 | [Modbus](../09-promyshlennost/modbus.md) | Приложения | [Промышленные сети (OT)](../09-promyshlennost/README.md) | Прикладной (уровень 7) | TCP 502 | TCP | Спецификации Modbus.org |

## Сколько материала

- Протоколов: **39**
- Шагов с подробным объяснением: **231**
- Строк в таблицах пакетов: **557**

---

[← К оглавлению](../README.md) · [Глоссарий](glossary.md) · [Порты и RFC](ports.md)
