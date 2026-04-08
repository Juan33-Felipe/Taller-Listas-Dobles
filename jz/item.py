class Story:
    def __init__(self, user, image_file):
        self.user = user
        self.image_file = image_file  
        self.next = None
        self.prev = None