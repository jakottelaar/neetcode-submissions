func twoSum(nums []int, target int) []int {
    for i, _ := range nums {
		for j, _ := range nums {
			if nums[i] + nums[j] == target {
				if i != j {
					return []int{i,j}
				}
			}
		}
	}

	return []int{}
}
