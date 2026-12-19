# https://en.wikipedia.org/wiki/MIT_License
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import sys
import tempfile
from os.path import join
from time import sleep

import requests

API = 'https://api.acme.codes'
EMAIL = 'name@example.com'  # Member email verified within the last 31 days.
LOCAL_IMAGE = 'uploadMe.jpg'
session = requests.Session()


def post_order(body):
    response = session.post(API + '/v1/orders', json=body, timeout=60)
    if response.status_code != 201:
        print('Create failed: ' + str(response.status_code))
        print(response.text)
        sys.exit(1)
    return response.json()


holder = post_order({
    'anim': 'Still',
    'format': 'JSON',
    'email': EMAIL,
    'waitForImage': True,
})
holder_id = holder['orderNumber']
print('Image holder: ' + holder_id)

with open(LOCAL_IMAGE, 'rb') as handle:
    uploaded = session.post(
        API + '/v1/orders/' + holder_id + '/image',
        data={'email': EMAIL},
        files={'ufile': handle},
        timeout=60,
    )
if uploaded.status_code != 200:
    print('Image upload failed: ' + str(uploaded.status_code))
    print(uploaded.text)
    sys.exit(1)
print(uploaded.json())

order = post_order({
    'msg': 'ThisDemoCodeMadeFromPythonClientWithImage',
    'anim': 'Spin',
    'xres': 800,
    'yres': 800,
    'email': EMAIL,
    'imageFrom': holder_id,
})
order_number = order['orderNumber']
progress_url = API + '/v1/orders/' + order_number + '/progress'
mp4_url = API + '/v1/orders/' + order_number + '/mp4'
print('The new order number is: ' + order_number)
print('The temporary mp4 file will be: ' + mp4_url)

progress = 0
while progress < 100:
    sleep(2)
    info = session.get(progress_url, timeout=60).json()
    stage = str(info.get('stage', ''))
    print(str(info.get('progress')) + '% complete, currently in stage "' + stage + '"')
    if stage.startswith('Failed'):
        print(stage)
        sys.exit(1)
    progress = float(info.get('progress') or 0)

mp4 = session.get(mp4_url, timeout=120)
saved = join(tempfile.gettempdir(), order_number + '.mp4')
print('Saving file to: ' + saved)
with open(saved, 'wb') as handle:
    for chunk in mp4.iter_content(4096):
        handle.write(chunk)
print('Done.')
