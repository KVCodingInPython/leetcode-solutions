class Solution(object):
    def reformatDate(self, date):
        """
        :type date: str
        :rtype: str
        """
        res_date = ""
        n = len(date)
        year = date[n - 4:]
        month = date[n - 8: n - 5]
        day = ""
        
        months = {"Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04", "May": "05", "Jun": "06", "Jul": "07", "Aug": "08", "Sep": "09", "Oct": "10", "Nov": "11", "Dec": "12"}

        for i in range(n - 9):
            if date[i].isdigit():
                day += date[i]

            else:
                break
        
           
        res_date += year
        res_date += "-"
        res_date += months[month]
        res_date += "-"

        if len(day) == 1:
            res_date += "0"
            res_date += day
        else:
            res_date += day

        return res_date
        
        
        
