import os
os.chdir(os.path.dirname(__file__))
file = 'input.txt'
# file = 'ex.txt'
with open(file) as f:
    button_strs = f.read().strip().split()

class Microwave:
    def __init__(self):
        self.buttons = []
    def reset_display(self, reset_value=0):
        self.display_text = str(reset_value)
        self.display_number = reset_value
    def add_button(self, button_str):
        button_str = button_str.strip("[]")
        if button_str == "oct":
            button_press = lambda : self.oct_press()
        elif button_str == "bksp":
            button_press = lambda : self.bksp_press()
        elif button_str[0] == '*':
            button_press = lambda : self.multiply_press(int(button_str[1:]))
        elif button_str[0] == '/':
            button_press = lambda : self.divide_press(int(button_str[1:]))
        elif button_str.isdigit():
            button_press = lambda : self.append_press(button_str)
        else:
            value_1_str, value_2_str = button_str.split("->")
            button_press = lambda : self.replace_press(value_1_str, value_2_str)
        self.buttons.append(button_press)
    def append_press(self, value_str):
        if self.display_number == 0:
            self.display_text = value_str
        else:
            self.display_text += value_str
        self.display_number = int(self.display_text)
    def multiply_press(self, value_int):
        self.display_number *= value_int
        self.display_text = str(self.display_number)
    def divide_press(self, value_int):
        self.display_number //= value_int
        self.display_text = str(self.display_number)
    def replace_press(self, value_1_str, value_2_str):
        self.display_text = self.display_text.replace(value_1_str, value_2_str)
        self.display_number = int(self.display_text)
    def oct_press(self):
        self.display_text = oct(self.display_number).replace("0o", '')
        self.display_number = int(self.display_text)
    def bksp_press(self):
        if len(self.display_text) == 1:
            self.display_text = '0'
        else:
            self.display_text = self.display_text[:-1]
        self.display_number = int(self.display_text)
    def part_1(self):
        numbers = set()
        def press_buttons_add_resulting_number(combination):
            self.reset_display()
            for button in combination:
                button()
            numbers.add(self.display_number)

        for button_1 in self.buttons:
            press_buttons_add_resulting_number((button_1,))
            for button_2 in self.buttons:
                press_buttons_add_resulting_number((button_1, button_2))
                for button_3 in self.buttons:
                    press_buttons_add_resulting_number((button_1, button_2, button_3))
        return sum(numbers)
    def part_2(self):
        numbers = set()
        # Exceeded Python's recursion depth
        # def add_button_press(display_number, display_number_str):
        #     if display_number in numbers or len(display_number_str) > 4:
        #         return
        #     numbers.add(display_number)
        #     for button in self.buttons:
        #         self.reset_display(display_number)
        #         button()
        #         add_button_press(self.display_number, self.display_text)
        # self.reset_display()
        # add_button_press(self.display_number, self.display_text)
        # return sum(numbers)

        # "Flatten" recursion
        display_numbers = [0]
        while display_numbers:
            display_number = display_numbers.pop()
            new_display_numbers = []
            for button in self.buttons:
                self.reset_display(display_number)
                button()
                if self.display_number in numbers or len(self.display_text) > 4:
                    continue
                numbers.add(self.display_number)
                new_display_numbers.append(self.display_number)
            display_numbers += new_display_numbers
        return sum(numbers)

microwave = Microwave()
for button_str in button_strs:
    microwave.add_button(button_str)
print("1st:",microwave.part_1())
print("2nd:",microwave.part_2())