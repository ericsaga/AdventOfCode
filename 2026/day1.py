from day_base import Day

class Day1(Day):

    def __init__(self):
        super().__init__(2026, 1, 'Dusty Shed', debug=False, expected_a=186276, expected_b=193050)

    def part_a(self):
        counts = dict()
        for line in self.input:
            counts[line] = counts.get(line,0)+1
        freq = sorted([(int(key),value) for key,value in counts.items()], key= lambda x: x[1],reverse=True)
        return freq[0][0]*freq[1][0]*freq[2][0]
    def part_b(self):
        counts = dict()
        for line in self.input:
            counts[line] = counts.get(line, 0) + 1
        freq = sorted([(int(key), value) for key, value in counts.items()], key=lambda x: x[1], reverse=False)
        return freq[0][0] * freq[1][0] * freq[2][0]

if __name__ == '__main__':
    (Day1()).run()

