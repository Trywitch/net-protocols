# Карта связей протоколов

Схема собрана из связей, перечисленных на страницах протоколов. Стрелка `A → B` читается как «A опирается на B» или «A использует B»; подпись уточняет характер связи.

```mermaid
flowchart LR
  subgraph g_04_veb["Веб и приложения"]
    http["HTTP"]
    https["HTTPS"]
    websocket["WebSocket"]
    webrtc["WebRTC"]
    sip["SIP"]
    rtsp["RTSP"]
    rtmp["RTMP"]
  end
  subgraph g_03_transport["Транспорт"]
    quic["QUIC"]
    tcp["TCP"]
    udp["UDP"]
  end
  subgraph g_02_infrastruktura["Инфраструктура сети"]
    ip["IP"]
    bgp["BGP"]
    ipv6["IPv6"]
    dhcp["DHCP"]
    icmp["ICMP"]
    igmp["IGMP"]
    ntp["NTP"]
    ethernet["Ethernet"]
    pppoe["PPPoE"]
    wifi["Wi-Fi"]
    portal["Captive Portal"]
  end
  subgraph g_05_imena["DNS и имена"]
    dns["DNS"]
    doh["DNS over HTTPS"]
    dnssec["DNSSEC"]
  end
  subgraph g_07_bezopasnost["Безопасность"]
    wpa3["WPA3"]
    radius["RADIUS"]
    ssh["SSH"]
    tls["TLS/SSL"]
    wireguard["WireGuard"]
    ipsec["IPsec"]
  end
  subgraph g_06_pochta_fayly["Почта и файлы"]
    smtp["SMTP"]
    pop3["POP3"]
    imap["IMAP"]
    ftp["FTP"]
    smb["SMB"]
  end
  subgraph g_08_proksi["Прокси"]
    proxy["HTTP Proxy"]
    socks["SOCKS5"]
    reverse["Reverse Proxy"]
  end
  subgraph g_09_promyshlennost["Промышленность (OT)"]
    modbus["Modbus"]
  end

  http -->|"работает поверх"| tcp
  http -->|"использует для поиска"| dns
  http -->|"шифруется в HTTPS"| tls
  http -->|"расширяет"| websocket
  http -->|"может идти через"| proxy
  http -->|"может стоять за"| reverse
  https -->|"защищённая версия"| http
  https -->|"использует"| tls
  https -->|"работает поверх"| tcp
  https -->|"сначала резолвит"| dns
  https -->|"может использовать"| doh
  https -->|"часто завершается на"| reverse
  websocket -->|"начинается как"| http
  websocket -->|"работает поверх"| tcp
  websocket -->|"шифруется в wss"| tls
  webrtc -->|"медиа поверх"| udp
  webrtc -->|"DTLS-рукопожатие"| tls
  webrtc -->|"похожая задача сигнализации"| sip
  sip -->|"сигнализация по"| udp
  sip -->|"или по"| tcp
  sip -->|"родственная технология"| webrtc
  rtsp -->|"управление по"| tcp
  rtsp -->|"медиа по RTP/UDP"| udp
  rtsp -->|"альтернатива для стриминга"| rtmp
  rtmp -->|"работает поверх"| tcp
  rtmp -->|"RTMPS"| tls
  rtmp -->|"альтернатива"| rtsp
  quic -->|"работает поверх"| udp
  quic -->|"встроенный TLS 1.3"| tls
  quic -->|"несёт HTTP/3"| http
  quic -->|"конкурирует с"| tcp
  tcp -->|"работает поверх"| ip
  tcp -->|"несёт"| http
  tcp -->|"несёт"| tls
  tcp -->|"альтернатива"| udp
  tcp -->|"конкурирует"| quic
  udp -->|"работает поверх"| ip
  udp -->|"обычно используется"| dns
  udp -->|"основа"| quic
  udp -->|"альтернатива"| tcp
  ip -->|"обычно поверх"| ethernet
  ip -->|"или поверх"| wifi
  ip -->|"несёт"| tcp
  ip -->|"несёт"| udp
  ip -->|"несёт"| icmp
  ip -->|"новая версия"| ipv6
  ip -->|"маршрутизация между сетями"| bgp
  bgp -->|"сессия по"| tcp
  bgp -->|"обменивается маршрутами для"| ip
  ipv6 -->|"заменяет"| ip
  ipv6 -->|"SLAAC вместо"| dhcp
  ipv6 -->|"использует ICMPv6"| icmp
  ipv6 -->|"работает поверх"| ethernet
  dns -->|"обычно по"| udp
  dns -->|"при больших ответах"| tcp
  dns -->|"приватная версия"| doh
  dns -->|"подписывает"| dnssec
  dns -->|"сообщает адрес DNS"| dhcp
  doh -->|"транспорт для"| dns
  doh -->|"работает через"| https
  doh -->|"шифрует"| tls
  doh -->|"не заменяет"| dnssec
  dnssec -->|"расширяет"| dns
  dnssec -->|"дополняет"| doh
  dhcp -->|"работает по"| udp
  dhcp -->|"выдаёт адрес"| ip
  dhcp -->|"DHCPv6/SLAAC"| ipv6
  dhcp -->|"передаёт адрес"| dns
  icmp -->|"внутри"| ip
  icmp -->|"ICMPv6"| ipv6
  igmp -->|"внутри"| ip
  igmp -->|"multicast в LAN"| ethernet
  ntp -->|"работает по"| udp
  ntp -->|"может получить адрес"| dhcp
  ethernet -->|"несёт"| ip
  ethernet -->|"инкапсулирует"| pppoe
  ethernet -->|"беспроводная альтернатива"| wifi
  pppoe -->|"поверх"| ethernet
  pppoe -->|"несёт"| ip
  wifi -->|"сегмент LAN"| ethernet
  wifi -->|"несёт"| ip
  wifi -->|"защищён WPA3"| wpa3
  wifi -->|"корпоративная аутентификация"| radius
  wpa3 -->|"защищает"| wifi
  wpa3 -->|"часто вместе"| radius
  radius -->|"аутентификация"| wifi
  radius -->|"для enterprise"| wpa3
  radius -->|"EAP-TLS"| tls
  portal -->|"перехватывает"| http
  portal -->|"опция 114"| dhcp
  portal -->|"после подключения"| wifi
  smtp -->|"работает поверх"| tcp
  smtp -->|"шифрование"| tls
  smtp -->|"MX-записи"| dns
  smtp -->|"получатель"| pop3
  smtp -->|"получатель"| imap
  pop3 -->|"работает поверх"| tcp
  pop3 -->|"шифрование"| tls
  pop3 -->|"отправка"| smtp
  imap -->|"работает поверх"| tcp
  imap -->|"шифрование"| tls
  imap -->|"отправка"| smtp
  ftp -->|"работает поверх"| tcp
  ftp -->|"SFTP"| ssh
  ftp -->|"FTPS"| tls
  ftp -->|"альтернатива"| smb
  smb -->|"работает поверх"| tcp
  smb -->|"альтернатива"| ftp
  ssh -->|"работает поверх"| tcp
  ssh -->|"родственная криптография"| tls
  ssh -->|"похожая модель ключей"| wireguard
  ssh -->|"ssh -D"| socks
  tls -->|"работает поверх"| tcp
  tls -->|"защищает"| https
  tls -->|"используется"| doh
  tls -->|"STARTTLS"| smtp
  tls -->|"STARTTLS"| imap
  tls -->|"STLS"| pop3
  tls -->|"FTPS"| ftp
  proxy -->|"проксирует"| http
  proxy -->|"CONNECT-туннель"| https
  proxy -->|"альтернатива"| socks
  proxy -->|"противоположная роль"| reverse
  socks -->|"проксирует"| tcp
  socks -->|"поддерживает"| udp
  socks -->|"альтернатива"| proxy
  socks -->|"ssh -D"| ssh
  reverse -->|"принимает"| http
  reverse -->|"завершает TLS"| https
  reverse -->|"offload"| tls
  reverse -->|"противоположная роль"| proxy
  wireguard -->|"работает поверх"| udp
  wireguard -->|"туннелирует"| ip
  wireguard -->|"альтернатива"| ipsec
  ipsec -->|"защищает"| ip
  ipsec -->|"альтернатива"| wireguard
  ipsec -->|"IKEv2 по"| udp
  modbus -->|"работает поверх"| tcp
  modbus -->|"типичная сеть"| ethernet
```

## Как читать схему

- **Веб и приложения** опираются на транспорт и DNS; HTTPS добавляет TLS.
- **Транспорт** (`TCP`, `UDP`, `QUIC`) работает поверх IP.
- **Инфраструктура** включает адресацию, маршрутизацию, канальный уровень и настройку узлов.
- **Безопасность** — сквозной слой: TLS защищает приложения, WPA3 — Wi-Fi, VPN — IP-трафик.
- **Прокси** — посредники; прямой и обратный прокси решают противоположные задачи.

## Ключевые цепочки

| Сценарий | Цепочка |
| --- | --- |
| Открыть HTTPS-сайт | DNS → TCP → TLS → HTTP → отрисовка |
| Видеозвонок | SIP/сигнализация → WebRTC (ICE/STUN) → UDP/SRTP |
| Отправить письмо | DNS MX → TCP → TLS → SMTP → POP3/IMAP у получателя |
| Корпоративный Wi-Fi | Wi-Fi → 802.1X/EAP → RADIUS → TLS |
| VPN между сетями | IP → IPsec (IKEv2 + ESP) или WireGuard поверх UDP |
| Промышленная сеть | Modbus → TCP → IP → Ethernet |

---

[← К оглавлению](README.md) · [Все протоколы](10-spravochnik/vse-protokoly.md)
