"""
Twas the Night Before Christmas
A scrolling display app for Thumby
By Clement Clarke Moore
"""

import thumby
import time

# Full text of "Twas the Night Before Christmas" by Clement Clarke Moore
POEM_TEXT = """'Twas the night before Christmas, when all through the house
Not a creature was stirring, not even a mouse;
The stockings were hung by the chimney with care,
In hopes that St. Nicholas soon would be there;
The children were nestled all snug in their beds;
While visions of sugar-plums danced in their heads;
And mamma in her 'kerchief, and I in my cap,
Had just settled our brains for a long winter's nap,
When out on the lawn there arose such a clatter,
I sprang from my bed to see what was the matter.
Away to the window I flew like a flash,
Tore open the shutters and threw up the sash.
The moon on the breast of the new-fallen snow,
Gave a lustre of midday to objects below,
When what to my wondering eyes did appear,
But a miniature sleigh and eight tiny rein-deer,
With a little old driver so lively and quick,
I knew in a moment he must be St. Nick.
More rapid than eagles his coursers they came,
And he whistled, and shouted, and called them by name:
"Now, Dasher! now, Dancer! now Prancer and Vixen!
On, Comet! on, Cupid! on, Donder and Blitzen!
To the top of the porch! to the top of the wall!
Now dash away! dash away! dash away all!"
As leaves that before the wild hurricane fly,
When they meet with an obstacle, mount to the sky;
So up to the housetop the coursers they flew
With the sleigh full of toys, and St. Nicholas too—
And then, in a twinkling, I heard on the roof
The prancing and pawing of each little hoof.
As I drew in my head, and was turning around,
Down the chimney St. Nicholas came with a bound.
He was dressed all in fur, from his head to his foot,
And his clothes were all tarnished with ashes and soot;
A bundle of toys he had flung on his back,
And he looked like a pedler just opening his pack.
His eyes—how they twinkled! his dimples, how merry!
His cheeks were like roses, his nose like a cherry!
His droll little mouth was drawn up like a bow,
And the beard on his chin was as white as the snow;
The stump of a pipe he held tight in his teeth,
And the smoke, it encircled his head like a wreath;
He had a broad face and a little round belly
That shook when he laughed, like a bowl full of jelly.
He was chubby and plump, a right jolly old elf,
And I laughed when I saw him, in spite of myself;
A wink of his eye and a twist of his head
Soon gave me to know I had nothing to dread;
He spoke not a word, but went straight to his work,
And filled all the stockings; then turned with a jerk,
And laying his finger aside of his nose,
And giving a nod, up the chimney he rose;
He sprang to his sleigh, to his team gave a whistle,
And away they all flew like the down of a thistle.
But I heard him exclaim, ere he drove out of sight—
"Happy Christmas to all, and to all a good night!"
"""

# Display settings
SCREEN_WIDTH = 72
SCREEN_HEIGHT = 40
LINE_HEIGHT = 8  # Default font is about 5x7, with a bit of spacing
TOP_PADDING_LINES = 5  # Blank rows before poem appears

# Scrolling state
scroll_y = 0
paused = False
scroll_speed = 0.4  # Positive values scroll upward, negative scroll downward
MIN_SPEED = -6.0
MAX_SPEED = 6.0
SPEED_INCREMENT = 0.1

# Prepare text lines for display
# Split into words and wrap them to fit the screen
def wrap_text(text, max_width):
    """Wrap text to fit within max_width pixels (roughly)"""
    words = text.split()
    lines = []
    current_line = ""
    
    for word in words:
        # Approximate character width (6 pixels per char including spacing)
        test_line = current_line + (" " if current_line else "") + word
        # Roughly 12 characters per 72-pixel width
        if len(test_line) <= 12:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    
    if current_line:
        lines.append(current_line)
    
    return lines

# Prepare wrapped text lines
wrapped_text = wrap_text(POEM_TEXT, SCREEN_WIDTH)
text_lines = [""] * TOP_PADDING_LINES + wrapped_text
total_height = len(text_lines) * LINE_HEIGHT
SCROLL_MIN = -SCREEN_HEIGHT
SCROLL_MAX = total_height + SCREEN_HEIGHT

# Button state tracking for debouncing
button_states = {
    'A': False,
    'B': False,
    'Up': False,
    'Down': False,
    'Left': False,
    'Right': False
}

def check_button_press(button, key):
    """Check if button was just pressed (not held)"""
    global button_states
    current = button.pressed()
    was_pressed = not button_states[key] and current
    button_states[key] = current
    return was_pressed

# Main loop
thumby.display.setFPS(30)

while True:
    # Handle button inputs
    if check_button_press(thumby.buttonA, 'A') or check_button_press(thumby.buttonB, 'B'):
        paused = not paused
    
    # Speed controls
    if thumby.buttonU.pressed() or thumby.buttonR.pressed():
        scroll_speed = min(scroll_speed + SPEED_INCREMENT, MAX_SPEED)
    
    if thumby.buttonD.pressed() or thumby.buttonL.pressed():
        scroll_speed = max(scroll_speed - SPEED_INCREMENT, MIN_SPEED)
    
    # Update scroll position if not paused
    if not paused:
        scroll_y += scroll_speed
        # Loop back to the beginning when we've scrolled through everything
        if scroll_y > SCROLL_MAX:
            scroll_y = 0
        elif scroll_y < SCROLL_MIN:
            scroll_y = SCROLL_MAX
    
    # Clear display
    thumby.display.fill(0)
    
    # Draw visible text lines
    y_pos = -int(scroll_y)
    for i, line in enumerate(text_lines):
        line_y = y_pos + (i * LINE_HEIGHT)
        
        # Only draw lines that are visible on screen
        if -LINE_HEIGHT <= line_y < SCREEN_HEIGHT:
            thumby.display.drawText(line, 0, line_y, 1)
    
    # Draw a small indicator in the corner to show paused state
    if paused:
        # Draw pause indicator (two vertical bars)
        thumby.display.drawFilledRectangle(SCREEN_WIDTH - 8, 0, 2, 5, 1)
        thumby.display.drawFilledRectangle(SCREEN_WIDTH - 4, 0, 2, 5, 1)
    
    # Update display
    thumby.display.update()
