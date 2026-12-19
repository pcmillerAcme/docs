
Image
#####

A custom picture can enter an order in three ways.

URL on the create
=================

Set ``img1`` to an absolute ``https`` URL. The service fetches it while creating the order. This works for a still PNG and for an animation. No second call is required.

.. code-block:: json

   {
     "msg": "https://myWebsite.com/productPurchasePage20",
     "anim": "Spin",
     "xres": 800,
     "yres": 800,
     "img1": "https://api.acme.codes/images/tests/img1.png"
   }

``imageRotation`` turns that picture. Allowed degrees are ``0``, ``90``, ``180``, ``270``, ``-90``, ``-180``, and ``-270``.

Local file
==========

The picture is stored on a holder order, then copied onto the order that renders. The email on these calls has to be a member email whose verification is current. Verification lasts 31 days. A failed email is rejected even when ``apiKey`` is also sent.

1. ``POST /v1/orders`` with ``anim`` ``Still``, ``format`` ``JSON``, that ``email``, and ``waitForImage`` true. ``201`` returns ``orderNumber``. This order does not render. ``format`` ``PNG`` is rejected here, and ``anim`` must be ``Still`` or ``uploadImageConfirmation``.

2. ``POST /v1/orders/{orderNumber}/image`` as ``multipart/form-data``. The file field is ``ufile``. Send the same ``email``. ``200`` returns JSON:

.. code-block:: json

   {"filename": "UploadedImage_00001.png", "order": "1629832688_3F9UYOQ9"}

The saved name is chosen by the service. A path in the client filename is rejected. The extension has to be a known image type. See `Formats <Formats.html>`_.

3. ``POST /v1/orders`` again with ``imageFrom`` set to the holder order number, the same ``email``, and the animation you want rendered. The service copies the file into the new order and that order enters the pipeline.

``imageFrom`` is rejected when the body also sends ``img1``, when the email does not match the holder, when the holder has no image, or when the holder was not created with ``waitForImage``. A finished customer order is not a source. The holder keeps its copy, so a preview and the animation can both use the picture.

Subscriber key
==============

A subscriber ``apiKey``, with no email, may upload onto an order that is already set to render. ``POST /v1/orders/{orderNumber}/image`` with the ``apiKey`` field and ``ufile``. ``200`` is the same JSON shape. The service replaces the picture and queues that order again.
