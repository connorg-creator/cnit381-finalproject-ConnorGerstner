import os
import sys
from ipaddress import ip_interface

import yaml
from jinja2 import Template


def main():
    with open('devices.yml') as f:
        data = yaml.safe_load(f)
    with open('template.j2') as f:
        template = Template(f.read(), trim_blocks=True, lstrip_blocks=True)

    seen = {}
    errors = []
    for dev in data['devices']:
        for intf in dev['interfaces']:
            where = dev['name'] + ' ' + intf['name']
            try:
                addr = ip_interface(intf['ip'])
            except ValueError:
                errors.append('INVALID IP ' + str(intf['ip']) + ' on ' + where)
                continue
            key = str(addr.ip)
            if key in seen:
                errors.append('DUPLICATE IP ' + key + ' on ' + where + ' and ' + seen[key])
            else:
                seen[key] = where
            intf['address'] = key
            intf['netmask'] = str(addr.netmask)

    if errors:
        for e in errors:
            print('ERROR:', e)
        sys.exit(1)

    os.makedirs('configs', exist_ok=True)
    for dev in data['devices']:
        text = template.render(name=dev['name'], interfaces=dev['interfaces'])
        with open('configs/' + dev['name'] + '.cfg', 'w') as out:
            out.write(text)
        print('Generated', dev['name'])
        print(text)


main()
