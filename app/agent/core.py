MAX_STEPS=5


def run_agent(text,parser):

    trace=[]

    state={}

    step=0

    while step<MAX_STEPS:

        result=parser(text)

        trace.append({
            "step":step,
            "action":"parse",
            "result":result
        })

        state.update(result)

        break

    return state,trace