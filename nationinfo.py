def _get_nationdict():
    nationdict = dict()
    with open('data/demonym.csv', 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            # we need to ensure flexibility if more han one demonym is listed
            nationdict[parts[2].strip()] = set(d.strip() for d in parts[3:] if d.strip())
    return nationdict

def get_nations():
    return set(_get_nationdict().keys())

def demonym_to_country_mapping():
    nations_map = _get_nationdict()
    demonym_to_country = dict()
    for country, demonyms in nations_map.items():
        for demonym in demonyms:
            demonym_to_country[demonym] = country
    return demonym_to_country