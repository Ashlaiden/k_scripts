def remove_item_from_list(data_list, columns):
    result = []
    final_result = list()
    if ',' in str(columns):
        temp = columns.split(',')
        for i in temp:
            if '-' in i:
                start, end = map(int, i.split('-'))
                if not end >= start:
                    start, end = end, start
                result_set = set(result)  # Convert the list to a set for faster lookup
                # print(f'result_set: {result_set}')
                result.extend(num for num in range(start, end + 1) if num not in result_set)
            elif str(i).isdigit() and int(i) not in result:
                result.append(int(i))
        # result = [int(x) for x in columns.split(',')]
        # print(result)
        return [data_list[i] for i in range(len(data_list)) if i + 1 not in result]
    elif '-' in str(columns):
        col = str(columns).split('-')
        if len(col) < 2:
            print('Invalid input,')
            return
        start, end = map(int, columns.split('-'))
        if not end >= start:
            start, end = end, start
        # result.extend(range(start, end + 1))
        result_set = set(result)  # Convert the list to a set for faster lookup
        result.extend(num for num in range(start, end + 1) if num not in result_set)
        return [data_list[i] for i in range(len(data_list)) if i+1 not in result]
    else:
        print('Invalid input!')


if __name__ == '__main__':
    # data = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19']
    data = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    print(data)
    inp = input('Enter: ')
    d = remove_item_from_list(data, inp)
    print(d)


