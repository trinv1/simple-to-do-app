import unittest
import os
import json
from todo import TodoList

class TestTodoList(unittest.TestCase):
    def setUp(self):
        self.test_filename = "test_todos.json"
        # Ensure the file does not exist before each test
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def tearDown(self):
        # Clean up the test file after each test
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_add_and_save(self):
        todo_list = TodoList(self.test_filename)
        todo_list.add_todo("Test task")
        self.assertTrue(os.path.exists(self.test_filename))
        with open(self.test_filename, 'r') as f:
            data = json.load(f)
            self.assertEqual(len(data), 1)
            self.assertEqual(data[0]['task'], "Test task")

    def test_load_from_file(self):
        with open(self.test_filename, 'w') as f:
            json.dump([{'task': "Saved task", 'completed': False}], f)
        todo_list = TodoList(self.test_filename)
        self.assertEqual(len(todo_list.list_todos()), 1)
        self.assertEqual(todo_list.list_todos()[0]['task'], "Saved task")

    def test_load_from_non_existent_file(self):
        todo_list = TodoList("non_existent_file.json")
        self.assertEqual(len(todo_list.list_todos()), 0)

    def test_load_from_corrupted_file(self):
        with open(self.test_filename, 'w') as f:
            f.write("this is not json")
        todo_list = TodoList(self.test_filename)
        self.assertEqual(len(todo_list.list_todos()), 0)

    def test_existing_functionality(self):
        todo_list = TodoList(self.test_filename)
        todo_list.add_todo("Task 1")
        todo_list.add_todo("Task 2")
        self.assertEqual(len(todo_list.list_todos()), 2)

if __name__ == '__main__':
    unittest.main()
