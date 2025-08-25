from pynput.mouse import Button, Controller
import time

mouse = Controller()

initial_position = mouse.position

print(f'the initial mouse position is: {initial_position}')

total_clicks = 10000
clicks = 0
wait = 0.04

while clicks < total_clicks:
	if mouse.position != initial_position:
		print('mouse moved, stopping script')
		break
	mouse.click(Button.left)
	clicks += 1
	time.sleep(wait)

print(f'finished, total clicks: {clicks}')
