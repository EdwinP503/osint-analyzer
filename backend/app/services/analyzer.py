from app.utils.extractors import extract_ips, extract_domains, extract_cves


def analyze_text(text):
    return {
        "ips": extract_ips(text),
        "domains": extract_domains(text),
        "cves": extract_cves(text)
    }