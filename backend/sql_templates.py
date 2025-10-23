# sql_templates.py

SEARCH_SCHEME = """
SELECT scheme_name, description, ministry, beneficiaries, launch_year
FROM schemes
WHERE scheme_name LIKE ? OR description LIKE ? OR ministry LIKE ?
LIMIT 5;
"""
