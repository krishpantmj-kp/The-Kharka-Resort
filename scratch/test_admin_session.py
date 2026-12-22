import urllib.request, urllib.parse, http.cookiejar, re

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

# 1. Get login page and CSRF token
resp = opener.open('http://127.0.0.1:8000/admin/login/')
html = resp.read().decode('utf-8')
csrf_match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html)
csrf_token = csrf_match.group(1) if csrf_match else ''

# 2. Post login
data = urllib.parse.urlencode({
    'username': 'admin',
    'password': 'admin12345',
    'csrfmiddlewaretoken': csrf_token,
    'next': '/admin/core/resortprofile/'
}).encode('utf-8')

req = urllib.request.Request(
    'http://127.0.0.1:8000/admin/login/',
    data=data,
    headers={'Referer': 'http://127.0.0.1:8000/admin/login/'}
)
resp = opener.open(req)
print('Redirect/Final URL:', resp.geturl())
print('Final Status:', resp.status)

# 3. Check resort profile page
resp_profile = opener.open('http://127.0.0.1:8000/admin/core/resortprofile/')
print('/admin/core/resortprofile/ Status:', resp_profile.status)
profile_html = resp_profile.read().decode('utf-8')
print('Has The Kharka Resort in page:', 'The Kharka Resort' in profile_html)
print('Has change_list_object_tools rendered:', 'add-row' in profile_html or 'Resort Profile' in profile_html)
