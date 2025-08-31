# Write a Python program to display the examination
# schedule. (extract the date from exam_st_date).
# exam_st_date = (11, 12, 2014)
# Sample Output : The examination will start from :
# 11 / 12 / 2014

exam_st_date = (11, 12, 2014)
date_str = "/".join(str(st_date) for st_date in exam_st_date)
print(date_str)
