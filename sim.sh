#!/bin/bash

while true
do
  # ===== GI Sawahan =====
  zabbix_sender -z 127.0.0.1 -s "GI_Sawahan" -k net.link -o 1
  zabbix_sender -z 127.0.0.1 -s "GI_Sawahan" -k net.delay -o $((RANDOM%120))
  zabbix_sender -z 127.0.0.1 -s "GI_Sawahan" -k net.loss -o $((RANDOM%12))
  zabbix_sender -z 127.0.0.1 -s "GI_Sawahan" -k net.ber -o 0.$((RANDOM%5))
  zabbix_sender -z 127.0.0.1 -s "GI_Sawahan" -k net.rx -o -$((RANDOM%70))
  zabbix_sender -z 127.0.0.1 -s "GI_Sawahan" -k net.tx -o -$((RANDOM%40))
  zabbix_sender -z 127.0.0.1 -s "GI_Sawahan" -k net.alarm -o $((RANDOM%2))

  # ===== GITET Krian =====
  zabbix_sender -z 127.0.0.1 -s "GITET_Krian" -k net.link -o 1
  zabbix_sender -z 127.0.0.1 -s "GITET_Krian" -k net.delay -o $((RANDOM%110))
  zabbix_sender -z 127.0.0.1 -s "GITET_Krian" -k net.loss -o $((RANDOM%11))
  zabbix_sender -z 127.0.0.1 -s "GITET_Krian" -k net.ber -o 0.$((RANDOM%9))
  zabbix_sender -z 127.0.0.1 -s "GITET_Krian" -k net.rx -o -$((RANDOM%80))
  zabbix_sender -z 127.0.0.1 -s "GITET_Krian" -k net.tx -o -$((RANDOM%60))
  zabbix_sender -z 127.0.0.1 -s "GITET_Krian" -k net.alarm -o $((RANDOM%4))

  sleep 5
done
