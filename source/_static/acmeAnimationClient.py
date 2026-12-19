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
session = requests.Session()

created = session.post(
    API + '/v1/orders',
    json={
        'msg': 'ThisDemoCodeMadeFromPythonClient',
        'anim': 'Spin',
        'xres': 800,
        'yres': 800,
    },
    timeout=60,
)
if created.status_code != 201:
    print('Create failed: ' + str(created.status_code))
    print(created.text)
    sys.exit(1)
order = created.json()
order_number = order['orderNumber']
progress_url = API + '/v1/orders/' + order_number + '/progress'
mp4_url = API + '/v1/orders/' + order_number + '/mp4'
print('The new order number is: ' + order_number)
print('The mp4 will be temporarily available at: ' + mp4_url)

progress = 0
info = {}
while progress < 100:
    sleep(2)
    polled = session.get(progress_url, timeout=60)
    info = polled.json()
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
