
Parameters
##########

Every field below is optional. They are JSON fields on ``POST /v1/orders``. On the live service, an empty object still creates an mp4 of the ``Exchange`` animation at 150 by 150.

The common fields are ``msg``, ``anim``, ``xres``, ``yres``, and, for a picture already on the web, ``img1``. A still image sets ``format`` to ``PNG``.

.. code-block:: json

   {
     "msg": "https://myWebsite.com/productPurchasePage20",
     "anim": "Spin",
     "xres": 1000,
     "yres": 1000,
     "img1": "https://myWebsite.com/images/product20.jpg"
   }

.. code-block:: json

   {
     "msg": "https://myWebsite.com/productPurchasePage20",
     "format": "PNG",
     "xres": 1000,
     "yres": 1000
   }

apiKey
------

A subscriber key. Without it, animated codes are demonstration codes: the scan opens an ACME page that shows your message, and the animation is watermarked. With a paid key, the message is embedded as sent.

anim
----

Animation name. ``GET /v1/anims`` lists the names. ``GET /v1/anims/{name}`` returns timing, price, and tags. The live default is ``Exchange``. Names are case sensitive.

Some animations set their own tile shape or renderer. If you omit ``renderer``, the animation's renderer is used. A value you send for ``renderer`` wins.

format
------

``JSON`` is the default and returns the order object at ``201``. The spelling is ``JSON``.

``PNG`` returns the still image bytes at ``201``. It selects the still animation. Pairing it with another ``anim`` is ``400``.

``html`` returns a page of links for the new order.

msg
---

The text embedded in the code. The default is ``https://acme.codes``. A URL, a product code, or any other string is accepted. Length and content still have to fit a scannable code at the resolution you ask for.

xres and yres
-------------

Width and height in pixels. The default is 150 by 150. The maximum on each side is 4097. An odd width is stored as the next even number, because the movie encoder requires it.

fps
---

Frames per second. The default is ``30``. Allowed numbers are ``15``, ``24``, ``25``, ``30``, ``48``, ``50``, and ``60``. Allowed names are ``game``, ``film``, ``pal``, ``ntsc``, ``show``, ``palf``, and ``ntscf``.

length
------

Length of the animation in seconds. It scales the animation's time blocks. Omit it to use the animation's own length.

blocks
------

Every animation is defined with subsections of the entire animation knowns as 'blocks'. In some cases there is only one block - Spin for example. Most animations have blocks that represent 4 timing subsections: the first un-moving qrcode, then the transition animation to an image, then an image hold, then an animation from an image to the qrcode. This framework allows for client customization of the time lengths of each of these subsections, giving significant flexibility for specific timing needs. This parameter provides replacement timing for the animation's blocks, in seconds. Each block is ``start-end``. Blocks are separated by commas. Floats are allowed.

``blocks`` of ``0-1,1-6,6-8,8-11`` holds the first block for one second, the second for five, the third for two, and the fourth for three. ``GET /v1/anims/{name}`` shows how many blocks that animation has. ``Spin`` has one. ``length`` still applies after this override.

mp4, gif, fbx, png, and frames
------------------------------

Booleans. On the live service ``mp4`` defaults to true and ``gif`` and ``fbx`` default to false. ``frames`` defaults to true. A still does not produce a movie, gif, or fbx.

A gif requires frames. Set ``frames`` true when ``gif`` is true.

img1
----

Absolute URL of a picture the service can fetch. See `Image <Image.html>`_.

imgScaleStill
-------------

How large ``img1`` sits on a still code. The default is ``0.33``. The service snaps the picture to whole code tiles and keeps the picture's proportions, so a margin of the background color can remain. Larger values are more likely to hurt scanning.

imageRotation
-------------

Degrees to turn ``img1``: ``0``, ``90``, ``180``, ``270``, ``-90``, ``-180``, or ``-270``.

email, waitForImage, and imageFrom
----------------------------------

Used together to upload a local file. See `Image <Image.html>`_. ``waitForImage`` true is only valid with ``anim`` ``Still`` or ``uploadImageConfirmation`` and ``format`` ``JSON``.

pixelColor, pixelIncandescenceColor, and pixelColorAlt1
--------------------------------------------------------

Tile colors as hex without a leading ``#``. The default tile color is ``000000``. Several colors may be comma-separated. ``pixelColorAlt1`` is a second color for animations that use one, such as a cube with different side colors.

bgpColor
--------

Background color as hex. The default is white: ``FFFFFF``.

pixelType
---------

Also known as tile shape. This is not the pixels of the delivered png files or animation, but rather the pixels of the qrcode. Allowed values are ``square``, ``cube``, ``circle``, ``sphere``, ``cubePyramid``, ``cubeAngledTop``, and ``cubeBeveled``. The default is ``square``. An animation may force its own shape.

eye colors
----------

Hex colors for the three finder 'eyes' in the corners of every qrcode. ``eyeColor`` tints every eye. ``eyeColorLL``, ``eyeColorUL``, and ``eyeColorUR`` tint one eye. ``irisColor`` and ``irisColorLL``, ``irisColorUL``, and ``irisColorUR`` tint the iris.

A second and third hex, ``eyeColor2`` and ``eyeColor3`` (and the per-eye ``eyeColorLL2`` form), make a gradient. ``eyeColorAngle``, ``eyeColorLLAngle``, ``eyeColorULAngle``, and ``eyeColorURAngle`` set the gradient angle.

chromaKeys, chromaRange, and transpTriggerValue
------------------------------------------------

``chromaKeys`` is one or more hex colors to treat as transparent in a supplied picture. The default key is ``FFFFFF``. ``chromaRange`` is how far a pixel may be from that color, from 0 through 255. The default is ``5``. ``transpTriggerValue`` is the cutoff used with that range. The default is ``0``.

transparentBackground and stencil
---------------------------------

``transparentBackground`` true hides the background plate. ``stencil`` true builds the code as light tiles for use over a dark picture. Scanning then depends on what you composite under the file. Both default to false.

fitFactor
---------

How much of the frame the code fills. The default is ``0.9``.

bitRate
-------

Target mp4 bitrate. ``0``, the default, lets the encoder choose. A higher number raises quality and file size.

renderer and arnoldQuality
--------------------------

``renderer`` is ``ogsRender``, ``maya_software``, ``moonray``, or ``maya_arnold``. Omit it to keep the animation's renderer. ``ogsRender`` is the hardware renderer and the service default when an animation does not name one.

``arnoldQuality`` is ``medium`` (the default), ``high``, or ``fastest``. Hardware renders ignore it. ``high`` turns Arnold motion blur on.

frameRanges and frameNumber
---------------------------

``frameRanges`` limits which frames are rendered. The value is a string of inclusive groups, for example ``[[40-50],[140-180]]``. Omit it to render every frame. ``frameNumber`` selects one frame. The two cannot be used together. A still renders one frame and does not take ``frameRanges``.

pictureFrame
------------

Which layer the others scale to when an animation uses both the code and a picture. ``code`` (the default) or ``image``.

applyFrameNumbers
-----------------

``true`` draws the frame number on each frame. Used to check timing. The default is false.

random_seed
-----------

Integer seed for animations that use randomness. Omit it and the service picks one.

enhancedMessagePrivacy
----------------------

``true`` removes the message text from the stored order after the code is built. The default is false.

watermarkStyle
--------------

``payToUnlock`` (the default) or ``buyToRemove``. This chooses the demonstration watermark. A subscriber key does not get that watermark.
