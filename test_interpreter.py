import os
import subprocess
import sys
import tempfile
import unittest


class SpaceTests(unittest.TestCase):
    def test_spaces_are_optional(self):
        script = os.path.abspath('simplequiz_interpreter.py')
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, 'quiz.txt'), 'w') as quiz:
                quiz.write('Chapter Part  One\nQ: A   question\nwith  gaps\nA: An  answer\nmore   text\n')
            for flags, gap in [([], '  '), (['--collapse-spaces'], ' ')]:
                subprocess.check_call([sys.executable, script, 'quiz.txt'] + flags, cwd=folder)
                with open(os.path.join(folder, 'data.js')) as result:
                    output = result.read()
                self.assertIn('Part' + gap + 'One', output)
                self.assertIn('with' + gap + 'gaps', output)
                self.assertIn('An' + gap + 'answer', output)
                self.assertIn('A' + (' ' if flags else '   ') + 'question', output)
                self.assertIn('more' + (' ' if flags else '   ') + 'text', output)


if __name__ == '__main__':
    unittest.main()
