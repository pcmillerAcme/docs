
Formats
#######

Output
------

The create body turns products on with ``mp4``, ``gif``, ``fbx``, ``png``, and ``frames``.

- `mp4 <https://en.wikipedia.org/wiki/MPEG-4_Part_14>`_ is the default movie for an animation.
- `png <https://en.wikipedia.org/wiki/Portable_Network_Graphics>`_ is a still code, and it is also each frame of an animation.
- `gif <https://en.wikipedia.org/wiki/GIF>`_ is off unless ``gif`` is true. It is large, slow to build, and limited in color. A gif requires ``frames`` true.
- `fbx <https://en.wikipedia.org/wiki/FBX>`_ is off on the live service unless ``fbx`` is true. It is the geometry and animation file.
- The frame zip is ``GET /v1/orders/{id}/frames/all.zip`` after the frames exist. It is not a create field.

Input
-----

``img1`` and ``POST /v1/orders/{id}/image`` accept these filename extensions:

``bmp``, ``deepexr``, ``dib``, ``eps``, ``exr``, ``gif``, ``icns``, ``ico``, ``im``, ``jpeg``, ``jpg``, ``msp``, ``paml``, ``pcx``, ``pdf``, ``ppm``, ``png``, ``sgi``, ``spider``, ``svg``, ``tga``, ``tif``, ``webp``, ``xbm``, ``xvThumbnails``.

Prefer jpeg, png, or tif. Many of the other extensions have variants the pipeline does not accept. If a file is rejected, convert it to a picture a browser can display and send that.

An animated gif is not played. The first frame is the picture that goes into the code.
