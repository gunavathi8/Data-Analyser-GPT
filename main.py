import asyncio
from teams.analyzer_team import getDataAnalyzerTeam
from models.openai_model_client import getModelClient
from config.docker_util import getDockerCodeExecutor, start_docker_container, stop_docker_container
from autogen_agentchat.messages import TextMessage

async def main():

    openai_model_client = getModelClient()
    docker = getDockerCodeExecutor()

    team = getDataAnalyzerTeam(docker, openai_model_client)

    try:
        task = 'Can you analyze the data in the file data.csv and give the graph of the types of flowers in the dataset'

        await start_docker_container(docker)

        async for message in team.run_stream(task=task):
            print(message)

    except Exception as e:
        print(e)

    finally:
        await stop_docker_container(docker)

if __name__ == "__main__":
    asyncio.run(main())