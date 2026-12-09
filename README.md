# CNIT 381 Final Project

Team: Connor Gerstner

This project automates a pod of three Cisco ISR 4331 routers and two Catalyst 3650 switches. Six Ansible playbooks configure hostnames and addressing, EIGRP AS 100 with loopbacks, VLANs and trunks, NTP and logging, and back up every configuration. Because the routers have only two ports, the router triangle is built from VLANs 12, 13 and 23 over one trunk per router. A RESTCONF script reads the interfaces of a Catalyst 3650, and a Docker plus GitHub Actions pipeline validates the network intent on every push.

## Run the playbooks

From the repo root in the DEVASC VM (the Ansible vault password is required):

    ansible-galaxy collection install ansible.netcommon:==2.6.1 cisco.ios:==2.8.1 --force
    ansible-playbook playbooks/01_verify_connectivity.yml --ask-vault-pass
    ansible-playbook playbooks/02_base_config.yml --ask-vault-pass
    ansible-playbook playbooks/03_eigrp_config.yml --ask-vault-pass
    ansible-playbook playbooks/04_vlan_config.yml --ask-vault-pass
    ansible-playbook playbooks/05_services_config.yml --ask-vault-pass
    ansible-playbook playbooks/06_backup_config.yml --ask-vault-pass

## What each playbook does

- 01: confirms Ansible can log in to all five devices.
- 02: sets hostnames, interface and subinterface IPs and descriptions, and a login banner.
- 03: configures EIGRP AS 100 and three advertised loopbacks on each router.
- 04: creates VLANs 12, 13 and 23 and configures the trunks on both switches.
- 05: sets NTP to 216.239.35.0 and logging buffered 16384.
- 06: saves each running config into backups/, one file per device.

## RESTCONF

restconf/restconf-get.py reads the interfaces of Switch1 with a RESTCONF GET:

    export RC_PASS='<switch password>'
    python3 restconf/restconf-get.py

The matching PUT that creates Loopback1 was done in Postman.

## Pipeline

config-pipeline/ validates devices.yml (duplicate and invalid IPs fail) and renders configs. Run it in Docker with:

    cd config-pipeline
    docker build -t config-pipeline .
    docker run --rm config-pipeline

GitHub Actions (.github/workflows/network-ci.yml) runs the same generator on every push.
