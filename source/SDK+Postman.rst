
SDK
###

These clients call ``https://api.acme.codes/v1``. They are MIT licensed. Copy them and change the message, the animation, and the resolution.

The examples use the ``requests`` package. Install it with ``pip install requests`` before running the Python files.

Animated code
=============

`acmeAnimationClient.py <./_static/acmeAnimationClient.py>`_ creates one animation, polls ``/v1/orders/{id}/progress``, and saves the mp4.

`acmeWebAnimationClient.html <./_static/acmeWebAnimationClient.html>`_ does the same in a browser. Opening the page creates an order.

Still image
===========

`acmeStandardQrCodeClient.py <./_static/acmeStandardQrCodeClient.py>`_ posts ``format`` ``PNG`` and saves the PNG from the ``201`` body.

`acmeWebStandardCodeClient.html <./_static/acmeWebStandardCodeClient.html>`_ does the same in a browser. Opening the page creates an order. Save the picture and host it yourself. Generating a new code on every page view is only for trying the call.

Picture by URL
==============

`acmeStandardCodeWithImageClient.py <./_static/acmeStandardCodeWithImageClient.py>`_ sends ``img1`` on a still PNG create.

`acmeWebStandardCodeWithImageClient.html <./_static/acmeWebStandardCodeWithImageClient.html>`_ does the same in a browser, using the sample picture ``https://api.acme.codes/images/tests/img1.png``.

Local picture
=============

`acmeAnimationClientImageUpload.py <./_static/acmeAnimationClientImageUpload.py>`_ is the three-step sequence: a ``waitForImage`` holder, ``POST /v1/orders/{id}/image``, then a render order with ``imageFrom``. Set ``EMAIL`` to a member address verified within the last 31 days, and set the path of the picture.

`acmeWebAnimationClientImageUpload.html <./_static/acmeWebAnimationClientImageUpload.html>`_ is the same sequence in a browser. It asks for that email when a file is chosen. With no file, it creates an animation that has no custom picture.

curl
====

.. code-block:: bash

   curl -sS -D - -o order.json \
     -H "Content-Type: application/json" \
     -d "{\"msg\":\"Hello from curl\",\"anim\":\"Spin\",\"xres\":400,\"yres\":400}" \
     https://api.acme.codes/v1/orders

A ``201`` response has ``orderNumber`` in ``order.json``. Poll ``GET /v1/orders/{orderNumber}/progress`` until ``progress`` is 100, then download ``GET /v1/orders/{orderNumber}/mp4``.

Postman
=======

These pages are the contract for ``/v1``. A Postman collection that follows them is published separately. Use the clients on this page until that collection matches these calls.
