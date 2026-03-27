import re


def extract_ips(text):
    return re.findall(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b', text)


def extract_domains(text):
    return re.findall(r'\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b', text)


def extract_cves(text):
    return re.findall(r'CVE-\d{4}-\d{4,7}', text)