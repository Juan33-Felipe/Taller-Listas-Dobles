from item import Story

class Carousel:
    def __init__(self):
        self.first = None
        self.current = None

    def add_story(self, user, image_file):
        # Asegúrate de que item.py también use 'image_file'
        new_story = Story(user, image_file)
        if not self.first:
            self.first = new_story
            new_story.next = new_story
            new_story.prev = new_story
            self.current = new_story
        else:
            last = self.first.prev
            last.next = new_story
            new_story.prev = last
            new_story.next = self.first
            self.first.prev = new_story

    def load_default_stories(self):
        # Cambiado todo a .jpg (3 letras)
        self.add_story("Juan", "images/1.jpg")
        self.add_story("Pedro", "images/2.jpg")
        self.add_story("Maria", "images/3.jpg")
        self.add_story("Jose", "images/4.jpg")
        self.add_story("Ana", "images/5.jpg")
        self.add_story("Luis", "images/6.jpg")

    def move_forward(self):
        if self.current:
            self.current = self.current.next
        return self.current

    def move_backward(self):
        if self.current:
            self.current = self.current.prev
        return self.current