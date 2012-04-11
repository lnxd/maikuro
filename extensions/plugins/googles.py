def search(query, full):
    """
    By Alex 10-APR-2012
    """
    from urllib import urlencode
    from urllib import urlopen
    from json import loads as j_loads
    query = urlencode ( { 'q' : query } )
    response = urlopen ( 'http://ajax.googleapis.com/ajax/services/search/web?v=1.0&' + query ).read()
    json = j_loads ( response )
    results = json [ 'responseData' ] [ 'results' ]
    out_str = "Search returned the following results:"
    for result in results:
        title = result['title']
        url = result['url']  
        desc = result['content']
        output = ( title )
        if full == True:
            output = "\n\n" + stripHTMLTags(title) + "\n" + stripHTMLTags(desc) + "\n" + url
        else:
            output = "\n\n" + stripHTMLTags(title) + "\n" + url
        out_str += output
    return out_str

def stripHTMLTags(html):
    # A third party HTML stripping function was removed before publishing
    return html
