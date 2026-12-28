import bounded_image_navigation as api

empty = api.ImageNavigation([])
assert empty.current is None and empty.move(1) is None
assert not empty.can_go_forward and not empty.can_go_back
images = api.ImageNavigation(['a.png', 'b.jpg'])
assert images.move(-1) == 'a.png' and images.can_go_forward
assert images.move(1) == 'b.jpg' and images.can_go_back
assert not images.can_go_forward and images.move(1) == 'b.jpg'
assert images.move(-1) == 'a.png' and not images.can_go_back
print('Passed')
