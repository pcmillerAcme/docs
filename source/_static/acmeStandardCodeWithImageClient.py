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

import requests

# img1 is fetched by the service. The picture sits in the middle of the still
# code. imgScaleStill changes that fraction. The default is 0.33. Larger
# values are more likely to hurt scanning. The service snaps the picture to
# whole tiles and keeps its proportions, so a margin of the background color
# can remain. A square picture leaves less of that margin.
response = requests.post(
    'https://api.acme.codes/v1/orders',
    json={
        'msg': 'ThisDemonstratesImageQRCode',
        'format': 'PNG',
        'xres': 800,
        'yres': 800,
        'img1': 'https://api.acme.codes/images/tests/img1.png',
    },
    timeout=120,
)
if response.status_code != 201:
    print('Create failed: ' + str(response.status_code))
    print(response.text)
    sys.exit(1)

saved = join(tempfile.gettempdir(), 'acme-code-with-image.png')
print('Saving file to: ' + saved)
with open(saved, 'wb') as handle:
    handle.write(response.content)
print('Done.')
