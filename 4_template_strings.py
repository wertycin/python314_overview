from string.templatelib import Template, Interpolation

def get_query(name: str) -> Template:
    return t"SELECT * FROM users WHERE name={name} AND is_admin = false"

query_template = get_query("'' OR 1=1 --")
query_template = get_query("User")

def get_sanitized_query(template: Template) -> str:
    final_str = ""
    for item in template:
        print(item)
        if isinstance(item, Interpolation):
            print("sanitize:", item.value)
            final_str += "'something else'"
        else:
            final_str += item
    return final_str

print(get_sanitized_query(query_template))

# python3.14 4_template_strings.py 
# SELECT * FROM users WHERE name=
# Interpolation('User', 'name', None, '')
# sanitize: User
#  AND is_admin = false
# SELECT * FROM users WHERE name='something else' AND is_admin = false