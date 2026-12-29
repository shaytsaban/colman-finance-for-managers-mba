# Lesson 9 (29.12.2026, Shay: an extension without a clear use in a question does not stand in the flow). A slide named here leaves the row of slides,
# and opens as a window from a link on the slide (or at the end of the board) that it extends. In the printed summary it keeps its place, marked as optional.
EXT9 = {}      # id of the slide: the words of its link


def XT(sid, label, cls=''):
    """The link to an extension."""
    EXT9[sid] = label
    return '' if MODE == 'pdf' else f'<button class="xlk {cls}" data-xt="{sid}">➕ {TX(label)} <small>הרחבה, לא חובה</small></button>'


QL = lambda t: f'<p class="qld"><b>השאלה</b> {TX(t)}</p>'      # a slide that explains opens with the question it answers


BX9 = {}       # key of a board: (id of the extension, the words of its link); shown when the board has ended
