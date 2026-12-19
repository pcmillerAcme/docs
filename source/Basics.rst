
Basics
######

The service has two create sequences. Both start with ``POST https://api.acme.codes/v1/orders`` and a JSON body. Send ``Content-Type: application/json``.

Animated code
=============

Animation creation takes longer than the typical HTTP response. So the standard sequence is: create the order, poll progress, then download the file.

1. ``POST /v1/orders`` with the order fields. ``201`` returns JSON with ``orderNumber``, a ``progress`` URL, and the file URLs that this order will produce.
2. ``GET /v1/orders/{orderNumber}/progress`` until ``progress`` is ``100``. Other states of the creation process are reported in the response.
3. ``GET`` the media URL from the create response, or ``GET /v1/orders/{orderNumber}/mp4``.

A media read before the file exists returns ``202``. Poll progress and request the file again.

.. code-block:: json

   {
     "msg": "https://myWebsite.com/productPurchasePage20",
     "anim": "Spin",
     "xres": 800,
     "yres": 800
   }

.. code-block:: json

   {
     "orderNumber": "1629832688_3F9UYOQ9",
     "progress": "https://api.acme.codes/v1/orders/1629832688_3F9UYOQ9/progress",
     "mp4": "https://api.acme.codes/v1/orders/1629832688_3F9UYOQ9/AcmeCode_810403.mp4"
   }

The service defaults are animation ``Exchange``, 150 by 150, 30 frames per second, and an mp4. Gif and fbx are off unless you set them to true. Individual frames and zip file of frames are also available.

Still image
===========

A still PNG is one call and the response body is the PNG.

.. code-block:: json

   {
     "msg": "https://myWebsite.com/productPurchasePage20",
     "format": "PNG",
     "xres": 800,
     "yres": 800
   }

``format`` ``PNG`` selects the still animation. The response is ``201`` and the PNG bytes. ``format`` ``PNG`` together with a non-still ``anim`` is ``400``.

A public image can be placed in the code with ``img1`` set to an ``https`` URL the service can fetch. A file from the caller's disk uses the sequence on the `Image <Image.html>`_ page.

