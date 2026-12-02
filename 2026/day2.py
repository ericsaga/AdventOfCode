from day_base import Day


class Day2(Day):

    def __init__(self):
        super().__init__(2026, 2, 'Fulminating Farmland', debug=False, expected_a=16)
        
    def part_a(self):
        program = self.input[0]
        idx=0
        i=0
        waypoint = "roygbv"
        while idx<len(program):
            while waypoint[i%6]!=program[idx]:
                i +=1
            idx+=1
            i+=1
        return i-1


if __name__ == '__main__':
    (Day2()).run()

