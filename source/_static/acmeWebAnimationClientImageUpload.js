// https://en.wikipedia.org/wiki/MIT_License
// Permission is hereby granted, free of charge, to any person obtaining a copy
// of this software and associated documentation files (the "Software"), to deal
// in the Software without restriction, including without limitation the rights
// to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
// copies of the Software, and to permit persons to whom the Software is
// furnished to do so, subject to the following conditions:
//
// The above copyright notice and this permission notice shall be included in all
// copies or substantial portions of the Software.
//
// THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
// IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
// FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
// AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
// LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
// OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
// SOFTWARE.

let orderRequestJson = null;
let mp4Animation = null;

function postJson(url, body, on201)
    {
    let request = getAbstractedXmlObj();
    request.onreadystatechange = function()
        {
        if (request.readyState === 4)
            {
            if (request.status === 201)
                on201(JSON.parse(request.responseText));
            else
                document.getElementById('orderStage').innerHTML =
                    'Create failed: ' + request.status + ' ' + request.responseText;
            }
        };
    request.open('POST', url);
    request.setRequestHeader('Content-Type', 'application/json');
    request.send(JSON.stringify(body));
    }

function showOrder(order)
    {
    orderRequestJson = order;
    document.getElementById('orderNumber').innerHTML = order.orderNumber;
    document.getElementById('mp4File').innerHTML =
        'https://api.acme.codes/v1/orders/' + order.orderNumber + '/mp4';
    queryAndUpdateProgress();
    }

function getQrCode()
    {
    mp4Animation = document.getElementById("mp4Animation");
    mp4Animation.setAttribute("src", "");
    let fileInput = document.getElementById('acmeUploadFile');
    let chosen = fileInput.files && fileInput.files[0];
    if (!chosen)
        {
        postJson('https://api.acme.codes/v1/orders', {
            msg: 'ThisDemoCodeMadeFromAnimationImageClient',
            anim: 'Spin',
            xres: 800,
            yres: 800
            }, showOrder);
        return;
        }
    let email = document.getElementById('acmeEmail').value.trim();
    if (!email)
        {
        document.getElementById('orderStage').innerHTML =
            'A local picture needs a member email verified within the last 31 days.';
        return;
        }
    postJson('https://api.acme.codes/v1/orders', {
        anim: 'Still',
        format: 'JSON',
        email: email,
        waitForImage: true
        }, function(holder)
        {
        let upload = getAbstractedXmlObj();
        let form = new FormData();
        form.append('email', email);
        form.append('ufile', chosen);
        upload.onreadystatechange = function()
            {
            if (upload.readyState !== 4)
                return;
            if (upload.status !== 200)
                {
                document.getElementById('orderStage').innerHTML =
                    'Image upload failed: ' + upload.status + ' ' + upload.responseText;
                return;
                }
            postJson('https://api.acme.codes/v1/orders', {
                msg: 'ThisDemoCodeMadeFromAnimationImageClient',
                anim: 'Spin',
                xres: 800,
                yres: 800,
                email: email,
                imageFrom: holder.orderNumber
                }, showOrder);
            };
        upload.open('POST', 'https://api.acme.codes/v1/orders/' + holder.orderNumber + '/image');
        upload.send(form);
        });
    }

function queryAndUpdateProgress()
    // Update progress until 100%
    {
    let progressRequest = getAbstractedXmlObj();
    progressRequest.tgtUrl = (
        'https://api.acme.codes/v1/orders/' +
        document.getElementById('orderNumber').innerHTML +
        '/progress');
    progressRequest.onreadystatechange = function()
        {
        if (progressRequest.readyState === 4 && progressRequest.status === 200)
            {
            let orderProgressJson = JSON.parse(progressRequest.responseText);
            document.getElementById('orderProgress').innerHTML =
                orderProgressJson.progress + "%";
            document.getElementById('orderStage').innerHTML =
                orderProgressJson.stage;
            if (Number(orderProgressJson.progress) >= 100)
                {
                mp4Animation.setAttribute(
                    "src",
                    document.getElementById("mp4File").innerHTML
                    )
                }
            else
                {
                // update every 3 seconds
                setTimeout(queryAndUpdateProgress, 3000);
                }
            }
        };
    progressRequest.open('GET', progressRequest.tgtUrl);
    progressRequest.send();
    }


function getAbstractedXmlObj()
    {
    let xmlhttp = null;
    if (window.XMLHttpRequest)
        {xmlhttp = new XMLHttpRequest();}
    else
        {xmlhttp = new ActiveXObject('Microsoft.XMLHTTP');}
    return xmlhttp;
    }



