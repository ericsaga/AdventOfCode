from day_base import Day

def num_in_range(num: int, range: list[int, int])-> bool:
    if num>=range[0] and num <= range[1]:
        return True
    return False

def split_range(num, ranges, index):
    ranges[index] = [ranges[index][0], num]
    ranges.append([num+1, ranges[index][1]])

class Day5(Day):
    def __init__(self):
        super().__init__(
            2025, 5, "Lobby", debug=False, expected_a=3, expected_b=14
        )

    def part_a(self):
        ranges = []
        ingredients = []
        fresh_ingredients = 0
        for line in self.input:
            if "-" in line:
                ranges.append([int(x) for x in line.split("-")])
            elif line:
                ingredients.append(int(line))

        for ingredient in ingredients:
            i=0
            for rng in ranges:
                is_fresh = num_in_range(ingredient, rng)
                if is_fresh:
                    fresh_ingredients +=1
                    break
        return fresh_ingredients


    def part_b(self):
        fresh_ranges = list()
        #
        # for line in self.input:
        #     if line.strip() == '':
        #         break
        #
        #     start, stop = line.split('-')
        #     fresh_ranges.append((int(start), int(stop)))
        #
        # fresh_ranges = sorted(fresh_ranges, key=lambda x: x[0])
        # i = 0
        #
        # while i < len(fresh_ranges) - 1:
        #     start, stop = fresh_ranges[i]
        #     next_start, next_stop = fresh_ranges[i + 1]
        #
        #     if next_start <= stop:
        #         fresh_ranges[i] = (start, max(stop, next_stop))
        #         fresh_ranges.remove((next_start, next_stop))
        #     else:
        #         i += 1

        ranges = []
        to_remove = []
        for line in self.input:
            if "-" in line:
                ranges.append([int(x) for x in line.split("-")])
        idx = 0
        to_remove = []
        while idx < len(ranges):
            idx_check = 0
            while idx_check < len(ranges):
                if idx!=idx_check and idx_check not in to_remove:
                    main_range = ranges[idx]
                    new_range = ranges[idx_check]
                    first_in_range = num_in_range(ranges[idx_check][0], ranges[idx])
                    second_in_range = num_in_range(ranges[idx_check][1], ranges[idx])
                    if any ([first_in_range, second_in_range]):
                        if first_in_range and not second_in_range:
                            ranges[idx] = [ranges[idx][0], ranges[idx_check][1]]
                        elif not first_in_range and second_in_range:
                            ranges[idx] = [ranges[idx_check][0], ranges[idx][1]]
                        # ranges.pop(idx_check)
                        to_remove.append(idx_check)
                idx_check += 1
            idx += 1
        ranges = [ranges[x] for x in range(len(ranges)) if x not in to_remove]
        total = 0


        # while idx < len(ranges):
        #     idx_check = 0
        #     while idx_check < len(ranges):
        #         if idx!=idx_check:
        #             main_range = ranges[idx]
        #             new_range = ranges[idx_check]
        #             first_in_range = num_in_range(ranges[idx_check][0], ranges[idx])
        #             second_in_range = num_in_range(ranges[idx_check][1], ranges[idx])
        #             if any ([first_in_range, second_in_range]):
        #                 print("we fucked up")
        #     idx_check +=1
        # idx+=1
        for rng in ranges:
            total += rng[1]-rng[0] +1
        # 143798408237968
        return total
        # ingredients = set()
        # fresh_ingredients = 0
        # for line in self.input:
        #     if "-" in line:
        #         start, end = line.split("-")
        #         ingredients.update(set(range(int(start),int(end)+1)))
        #
        # return len(ingredients)


if __name__ == "__main__":
    (Day5()).run()

    """
    10 - 15
    12 - 14
    
    13 - 18
    8 - 17
    8 - 12
    
    
    10-15 , 
    
    if both in range, ignore
    if first is, second not - >  [old_start, new_end]
    if first not, second yes ->  [new_start, old_end]
    CAN I HAVE  A FULLY OVERLAPPING RANGE? 2-10 and 3-6    
    
    
    
    
    
    
    
    
    
    """
