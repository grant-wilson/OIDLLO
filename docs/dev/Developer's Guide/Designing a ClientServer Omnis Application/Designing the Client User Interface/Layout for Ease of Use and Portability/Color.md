# Color

You should add color to a window with the goal of adding (but not determining) differentiation to the visual display, not just to make the window look good. Each person differs in their idea of what colors look good, and color usage differs widely between cultures. You can actually create a user interface that looks great to you but that offends another person with its inappropriateness.

You should develop your application as far as possible in black and white. When you think you have a usable, easily understood interface, add color to emphasize the various data elements.

## Accessibility Considerations

You should avoid using color as the only means of distinguishing an object. Most printers are black and white, and many monitors and laptop displays are grayscale. Users won't be able to distinguish the object if the color is gone. You should also realize that almost 11% of the population of North America and Europe is color blind.

## Cross-Platform Color Development

You should always create your custom color palette on a Windows machine for cross-platform applications. The color range of a VGA display is smaller and is shaped differently than a Macintosh display. You can display any VGA color on a Macintosh, but not the reverse: many Macintosh colors translate to complicated patterns rather than clear colors.

> **Note:** The same advice applies to patterns. In general, avoid using complicated patterns; if you do use patterns, develop them on the Windows side, then port them to the Macintosh and other systems.