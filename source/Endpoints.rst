
Endpoints
#########

The host is ``https://api.acme.codes``. ``{id}`` is the ``orderNumber`` from create.

``GET /v1`` returns the call names. Unknown ``/v1`` paths return ``404`` JSON. A verb the path does not allow returns ``405`` JSON, with an ``Allow`` header.

.. code-block:: json

   {
     "index": "/v1",
     "create": "POST /v1/orders",
     "pause": "POST /v1/orders/{id}/pause",
     "resume": "POST /v1/orders/{id}/resume",
     "cancel": "POST /v1/orders/{id}/cancel",
     "delete": "DELETE /v1/orders/{id}",
     "image": "POST /v1/orders/{id}/image",
     "anims": "/v1/anims",
     "version": "/v1/version"
   }

POST /v1/orders
===============

Creates one order. The body is a JSON object. An empty body uses the defaults. ``Content-Type`` must contain ``json`` when the body is not empty. The body limit is 1,000,000 bytes. A query string is ``400``. An unknown field is ``400``. Nested objects and arrays are ``400``. Strings, numbers, booleans, and ``null`` are accepted. ``null`` omits that field.

A successful JSON create is ``201``. ``Location`` is ``https://api.acme.codes/v1/orders/{orderNumber}``. The body contains ``orderNumber``, ``progress``, and a URL for each product the order will make (``mp4``, ``gif``, ``fbx``, ``png``).

``format`` ``PNG`` on a still waits for the image and returns ``201`` with the PNG bytes. Other accepted ``format`` values are ``JSON`` (the default) and ``html``. ``JSON`` is that exact spelling. ``html`` returns a page of links for the new order.

Field errors during create are ``400``. The body names the error, the cause, and an example. ``format`` ``PNG`` with a non-still ``anim`` is ``400``.

See `Parameters <Parameters.html>`_ for the fields and `Image <Image.html>`_ for pictures.

GET /v1/orders/{id}/progress
============================

``GET /v1/orders/{id}`` is the same document. Poll until ``progress`` is ``100``.

.. code-block:: json

   {
     "progress": 55.6,
     "queue": 0,
     "order": "1629832688_3F9UYOQ9",
     "stage": "Rendering",
     "serverBoot": "boot-id",
     "mayaRestarts": 0,
     "arnoldRestarts": 0,
     "paused": false,
     "cancelled": false
   }

``progress`` is a number from 0 to 100. ``queue`` is how many orders are waiting to start. ``stage`` is the current step. ``paused`` and ``cancelled`` report the control calls below. ``mayaRestarts`` and ``arnoldRestarts`` are counts, never negative. When the mp4 exists, the object also contains ``mp4``.

``stage`` moves through ``Order Creation``, ``Order Definition``, ``Animation``, ``Rendering``, ``Watermarking``, ``Gif Creation``, ``Mp4 Creation``, ``Internal File Verification``, ``External File Verification``, and ``Order Complete``. A failed order uses a ``stage`` that starts with ``Failed:``.

An unknown order is ``401``.

Media
=====

These reads return the file when it is ready.

- ``GET /v1/orders/{id}/mp4`` displays the mp4. ``GET /v1/orders/{id}/mp4-file`` downloads it.
- ``GET /v1/orders/{id}/gif`` and ``GET /v1/orders/{id}/gif-file``
- ``GET /v1/orders/{id}/fbx`` and ``GET /v1/orders/{id}/fbx-file``
- ``GET /v1/orders/{id}/png``
- ``GET /v1/orders/{id}/frames/{frame}`` is one PNG frame. ``{frame}`` is the frame number.
- ``GET /v1/orders/{id}/frames/all.zip`` is a zip of the frames.

``202`` means the file is not ready. Poll progress, then request it again. ``404`` means the order does not exist. ``500`` means the order failed.

The create response also names the published file, such as ``/v1/orders/{id}/AcmeCode_810403.mp4``. That URL is the static copy and is present once ``progress`` is ``100``.

File size
=========

``GET /v1/orders/{id}/mp4-file-info``, ``gif-file-info``, and ``fbx-file-info`` report the byte size.

``200`` returns ``{"fileSize": 12345}``. ``202`` returns ``{"status": 202}`` while the file is absent.

Control
=======

``POST /v1/orders/{id}/pause`` sets the order to paused and returns ``{"paused": true}``. It stays paused until resume. Rendering holds between frames.

``POST /v1/orders/{id}/resume`` clears the pause and returns ``{"paused": false}``. An order that is already running stays running.

``POST /v1/orders/{id}/cancel`` stops the order and keeps the files. The response is ``{"cancelled": true}``.

``DELETE /v1/orders/{id}`` removes the order and its published files. ``204`` has an empty body. A missing order that once had a valid id is also ``204``. An id that is not an order id is ``404``. An order that is still rendering, including a paused one, is ``409`` with ``{"error": "Order is still processing. Cancel it before deleting."}``. Cancel it, then delete it.

``POST /v1/orders/{id}/refresh`` starts the order's pipeline again. Success is the text ``Order refreshing...``.

An unknown order on pause, resume, or cancel is ``404`` JSON.

POST /v1/orders/{id}/image
==========================

Uploads one image into an existing order. ``multipart/form-data``, file field ``ufile``, plus ``email`` or ``apiKey``. See `Image <Image.html>`_. ``200`` returns ``{"filename", "order"}``. A missing order is ``404``. A missing credential, a mismatched email, or an email that is not verified within 31 days is ``401``.

GET /v1/anims
=============

Returns a JSON array of animation names. Each name is a legal ``anim`` value. Names are case sensitive.

``GET /v1/anims/Spin`` returns that animation's definition: timing, price, and tags. An unknown name is ``404``.

Preview movies of those names are described on the `thumbnails <thumbnails.html>`_ page. A human list is at `https://api.acme.codes/AnimationLibrary <https://api.acme.codes/AnimationLibrary>`_.

GET /v1/version
===============

Returns JSON with the running build: ``buildNumber``, ``buildTime``, ``version``, ``branch``, and ``buildMachine``.
