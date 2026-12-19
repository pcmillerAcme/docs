
.. |br| raw:: html

   <br>


.. |vid| raw:: html

    <video src="./_static/AcmeDocsTopAnimation.mp4" width="500" height="500" playsinline autoplay loop muted></video>

api.acme.codes
==============

Introduction
============

|vid|

This is the Rest API for `Animated Codes Made Easy LLC <https://www.acme.codes>`_ (ACME). It creates scannable codes, including QR Codes, as still images, and as short animated versions of QR codes, which are much more pleasing and self-documenting as to their content.

The service root is `https://api.acme.codes <https://api.acme.codes>`_, with primary endpoints under v1 ``https://api.acme.codes/v1``

Developers can make calls without an API key to explore the service, generating test animations that still prove API functionality. Without a subscriber API key, an animated code is a demonstration: the scan opens an ACME page that shows the message you sent, and the animation is watermarked in certain subframes of the animation. A paid subscriber ``apiKey`` embeds the message with no constraints or limits relating to our service. Write to `peter@acme.codes <mailto:peter@acme.codes?subject=From%20RTD:%20Interest%20in%20ACME%20Web%20Service>`_ for a key. Individual animations paid for through the `Animation Library <https://api.acme.codes/AnimationLibrary>`_ also are fully unlimited.

Order animation files (usually mp4s) created by the service are made available for download only temporarily. Animation completion notification emails provide multiple download options for the user to attain and publish as they wish.

``GET /v1`` returns the names of the calls. The sections below are the contract.

Certain design and architectural features of api.acme.codes are patented under `US 10,083,535 B2 <https://patents.google.com/patent/US10083535B2>`_.

'QR Code' is a registered trademark of DENSO WAVE INCORPORATED.

.. image:: ./_static/AcmeLogo.png


.. toctree::
   :maxdepth: 2
   :caption: Contents:

   Basics
   Endpoints
   Parameters
   Image
   Formats
   AnimationLibrary
   AnimationEngine
   thumbnails
   SDK+Postman

Indices and tables
==================

* :ref:`genindex`
* :ref:`search`
