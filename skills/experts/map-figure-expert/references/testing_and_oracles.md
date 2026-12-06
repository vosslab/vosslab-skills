# Verify the published view

- **Data:** Find two named values in the source and compare the actual displayed marks to them.
  Include a boundary case such as zero, missing data, a class cutoff, or a small denominator.
- **Geography:** Look at a known location, a boundary or coastline, and the extent. Check CRS
  and join counts before trusting plausible-looking alignment.
- **Encoding:** Read the figure once without the caption and then with it. The caption and
  legend should explain units, denominators, axes, and interval meaning without contradicting
  the graphic. Compare axes and class boundaries across panels meant to be compared.
- **Render:** Inspect the exact delivered file or embed at the smallest expected size and
  typical viewing distance. Check collisions, clipping, text size, and meaningful contrast.
- **Access:** Check the takeaway without color and without the image. Where required, verify
  that a reader can get exact values or equivalent detail from a table or description, and
  verify keyboard access to essential information in an interactive view.

Report which checks used actual data or a real render. A script's clean exit is not visual
verification; an attractive image is not evidence that the underlying values are correct.
