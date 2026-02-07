import distro
import psutil
import getpass
import platform
from utils import bytesToGib, get_ascii


disks = psutil.disk_partitions()
memory = psutil.virtual_memory()

username = getpass.getuser()
hostame = platform.node()
os = distro.name(pretty=True)
os_id = distro.id()

kernel_name = platform.system()
kernel_vers = platform.release()
arch = platform.machine()


info_lines = [
    f'{username}@{hostame}',
    f'{"-" * (len(username) + len(hostame) + 1)}',
    f'OS: {os} {arch}',
    f'Kernel: {kernel_name} {kernel_vers}',
    f'Memory: {bytesToGib(memory.used)} GiB / {bytesToGib(memory.total)} GiB ({memory.percent:.0f}%)',
]

for disk in disks:
    mp = disk.mountpoint
    usage = psutil.disk_usage(mp)
    info_lines.append(
        f'Disk ({mp}): {bytesToGib(usage.used)} GiB / {bytesToGib(usage.total)} GiB ({usage.percent:.0f}%) - {disk.fstype}'
    )

logo = get_ascii(os_id)
logo_lines = logo.splitlines()
logo_width = max(len(line) for line in logo_lines)

fetch = ''

for i,line in enumerate(logo_lines):
    line_width = len(line)
    info_line = '' if i + 1 > len(info_lines) else info_lines[i]
    fetch += line + (' ' * (logo_width - line_width)) + info_line + '\n'

print(fetch)