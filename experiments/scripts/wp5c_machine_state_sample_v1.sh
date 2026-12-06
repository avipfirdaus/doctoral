#!/bin/bash
# one-line machine sample: time, loadavg, MemAvailable, swap used, si/so (2 s), governor, top CPU procs
si_so=$(vmstat 2 2 | tail -1 | awk '{print $7"/"$8}')
printf '%s\tload=%s\tMemAvailable_kib=%s\tSwapUsed_kib=%s\tsi/so=%s\tgovernor=%s\n' "$(date '+%F %T %Z')" \
 "$(cut -d' ' -f1-3 /proc/loadavg)" "$(awk '/MemAvailable/{print $2}' /proc/meminfo)" \
 "$(awk '/SwapTotal/{t=$2}/SwapFree/{f=$2}END{print t-f}' /proc/meminfo)" "$si_so" \
 "$(sort -u /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | tr '\n' ',')"
