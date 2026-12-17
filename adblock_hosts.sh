#!/usr/bin/env sh
set -e

# Script was created by Greenboots on 03/29/2026, 20:12.
# "Integrated" adblock using hosts file.

MIRRORPATH='/usr/local/etc/hosts.d/mirrors'
CACHEFILE='/usr/local/etc/hosts.d/cache'
BASEFILE='/usr/local/etc/hosts.d/hosts.base'
TEMPFILE='/tmp/mirror.tmp'
MIRRORTEST='google.com'

enable_block(){
	if [ -f $CACHEFILE ]; then
		cat $BASEFILE $CACHEFILE >/tmp/hosts.tmp

		if ! diff /tmp/hosts.tmp /etc/hosts >/dev/null 2>&1; then
			cat $BASEFILE $CACHEFILE >/etc/hosts
			rm -f /tmp/hosts.tmp
		else
			echo "Bruh... It's already enabled!"
			rm -f /tmp/hosts.tmp
			exit 1
		fi
	else
		echo "[!] Try to update the adblock cache"
		exit 1
	fi
}

disable_block(){
	if ! diff $BASEFILE /etc/hosts >/dev/null 2>&1; then
		cat $BASEFILE >/etc/hosts
	else
		echo "Bruh... It's already disabled!"
		exit 1
	fi
}

download_update(){
	echo -n '[*] Checking the Internet connection...'
	if ping -c 1 -4 $MIRRORTEST >/dev/null 2>&1; then
		echo 'OK'
	else
		echo 'Failed'
		echo 'Check your Internet connection before'
		echo 'Trying it again.'
		exit 1
	fi

	for MIRRORFILE in $MIRRORPATH/*;do
		for MIRROR in $(cat $MIRRORFILE);do
			# Checking the connection status
			echo "[i] Trying $MIRROR"
			echo -n "[*] Checking if it exists..."
			STATUS=$(curl -sL -o /dev/null -w "%{http_code}\n" $MIRROR)

			if [ "$STATUS" -eq 200 ]; then
				echo "OK"
				echo -n "[*] Downloading..."
				curl -sSL $MIRROR > "$TEMPFILE"
				echo
			else
				echo 'Failed'
				echo "[X] Exit error: $STATUS"
				continue
			fi

			# Caching the list
			if [ -f $CACHEFILE ]; then
				if ! diff $TEMPFILE $CACHEFILE >/dev/null 2>&1;then
					echo -n "[*] Updating $CACHEFILE"

					rm -f "$CACHEFILE"
					cat "$TEMPFILE" >> "$CACHEFILE"
					rm -f "$TEMPFILE"

					echo
				else
					# Cleaning the temp file
					echo "[!] The cache's already up to date!"
					rm -f "$TEMPFILE"
				fi
			else
				echo -n "[*] Caching the mirror..."

				cat "$TEMPFILE" > "$CACHEFILE"
				rm -f "$TEMPFILE"

				echo
			fi
		done
	done
}

while getopts ':hsSd' OPT; do
	case $OPT in
		s)
            if [ $(id -u) -ne 0 ]; then
                echo "Run it as root."
                exit 1
            fi

			enable_block
			;;
		S)
            if [ $(id -u) -ne 0 ]; then
                echo "Run it as root."
                exit 1
            fi

			disable_block
			;;
		d)
            if [ $(id -u) -ne 0 ]; then
                echo "Run it as root."
                exit 1
            fi

			download_update
			;;
		h)
			echo "Usage:\n  $0 [command]"
			echo "Command:"
			echo "  -s        Activate the adblock"
			echo "  -S        Deactivate the adblock"
			echo "  -d        Download/update the adblock"
			echo "Help:"
			echo "  -h        Show this help menu"
			exit 0
			;;
		\?)
			echo "Invalid option: -$OPTARG"
			exit 1
			;;
	esac
done

exit 0
