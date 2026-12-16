
import { useEffect, useState } from 'preact/hooks';
import './app.css';

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

function App() {
  //Main application state
  const [games, setGames] = useState([]);
  const [library, setLibrary] = useState([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('');

  //RAWG game search state
  const [rawgSearch, setRawgSearch] = useState('');
  const [rawgResults, setRawgResults] = useState([]);
  const [rawgLoading, setRawgLoading] = useState(false);
  const [selectedRawgGame, setSelectedRawgGame] = useState(null);

  //Form fields for adding a game
  const [title, setTitle] = useState('');
  const [platform, setPlatform] = useState('PC');
  const [status, setStatus] = useState('backlog');

  //Load games and personal library from FastAPI
  async function loadLibrary() {
    try {
      const [gamesResponse, libraryResponse] = await Promise.all([
        fetch(`${API_URL}/games/`),
        fetch(`${API_URL}/library/`)
      ]);

      if (!gamesResponse.ok || !libraryResponse.ok) {
        throw new Error('Could not load your game library.');
      }

      const gamesData = await gamesResponse.json();
      const libraryData = await libraryResponse.json();

      setGames(gamesData);
      setLibrary(libraryData);

    } catch (error) {
      setMessage(error.message);

    } finally {
      setLoading(false);
    }
  }

  //Search RAWG for games
  async function searchRawg(event) {
    event.preventDefault();

    setMessage('');
    setSelectedRawgGame(null);

    if (!rawgSearch.trim()) {
      setRawgResults([]);
      return;
    }

    setRawgLoading(true);

    try {
      const response = await fetch(
        `${API_URL}/rawg/search?query=${encodeURIComponent(rawgSearch)}`
      );

      if (!response.ok) {
        throw new Error('Could not search RAWG.');
      }

      const data = await response.json();

      setRawgResults(data);

      if (data.length === 0) {
        setMessage('No games found. Try another search.');
      }

    } catch (error) {
      setMessage(error.message);

    } finally {
      setRawgLoading(false);
    }
  }

  //Select a RAWG search result
  function selectRawgGame(game) {
    console.log('Selecting RAWG game:', game);

    setSelectedRawgGame(game);
    setTitle(game.title);
    setMessage(`${game.title} selected!`);
  }

  //Load the library when the application starts
  useEffect(() => {
    loadLibrary();
  }, []);

  //Add a new game and place it into the personal library
  async function addGame(event) {
    event.preventDefault();
    setMessage('');

    try {
      //Create the game in the database
      const gameResponse = await fetch(`${API_URL}/games/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          title,
          rawg_id: selectedRawgGame?.rawg_id ?? null,
          release_date: selectedRawgGame?.release_date || null,
          cover_image: selectedRawgGame?.cover_image || null
        })
      });

      if (!gameResponse.ok) {
        throw new Error('Could not create game.');
      }

      const newGame = await gameResponse.json();

      //Add the game to the personal library
      const libraryResponse = await fetch(`${API_URL}/library/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          game_id: newGame.id,
          platform,
          status
        })
      });

      if (!libraryResponse.ok) {
        throw new Error(
          'Game created, but could not be added to your library.'
        );
      }

      //Clear the form and RAWG selection
      setTitle('');
      setSelectedRawgGame(null);
      setRawgSearch('');
      setRawgResults([]);

      setMessage('Game added successfully!');

      await loadLibrary();

    } catch (error) {
      setMessage(error.message);
    }
  }

  //Update a game's playing status
  async function updateStatus(entryId, newStatus) {
    try {
      const response = await fetch(`${API_URL}/library/${entryId}`, {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          status: newStatus
        })
      });

      if (!response.ok) {
        throw new Error('Could not update game status.');
      }

      setMessage('Game status updated!');

      await loadLibrary();

    } catch (error) {
      setMessage(error.message);
    }
  }

  //Remove a game from the personal library
  async function deleteGame(entryId) {
    if (!window.confirm('Remove this game from your library?')) {
      return;
    }

    try {
      const response = await fetch(`${API_URL}/library/${entryId}`, {
        method: 'DELETE'
      });

      if (!response.ok) {
        throw new Error('Could not remove game.');
      }

      setMessage('Game removed from library.');

      await loadLibrary();

    } catch (error) {
      setMessage(error.message);
    }
  }

  //Match library entries with their game information
  const libraryGames = library.map(entry => ({
    ...entry,
    game: games.find(game => game.id === entry.game_id)
  }));

  //Filter the personal library
  const filteredGames = libraryGames.filter(item =>
    item.game?.title.toLowerCase().includes(search.toLowerCase())
  );

  //Calculate dashboard statistics
  const completedCount = library.filter(
    item => item.status === 'completed'
  ).length;

  const playingCount = library.filter(
    item => item.status === 'playing'
  ).length;

  const backlogCount = library.filter(
    item => item.status === 'backlog'
  ).length;

  //Display loading screen while the library loads
  if (loading) {
    return <div className="loading">Loading Gamelogged...</div>;
  }

  return (
    <div className="app">

      {/* Main dashboard */}
      <main className="main-content">

        {/* Brand header */}
        <div className="brand-header">
          <h1>GAMELOGGED</h1>
        </div>

        <header className="topbar" id="dashboard">
          <div>
            <p className="eyebrow">YOUR GAMING HUB</p>
            <h2>Welcome Back!</h2>
          </div>
        </header>

        {/* Dashboard statistics */}
        <section className="stats">

          <div className="stat-card">
            <span>Total Games</span>
            <strong>{library.length}</strong>
          </div>

          <div className="stat-card">
            <span>Currently Playing</span>
            <strong>{playingCount}</strong>
          </div>

          <div className="stat-card">
            <span>Completed</span>
            <strong>{completedCount}</strong>
          </div>

          <div className="stat-card">
            <span>Backlog</span>
            <strong>{backlogCount}</strong>
          </div>

        </section>

        {/* Add game section */}
        <section className="add-section" id="add-game">

          {/* RAWG Game Search */}
          <div className="rawg-search-section">

            <h3>Discover Games</h3>

            <p>Search the RAWG database to find your game.</p>

            <form onSubmit={searchRawg} className="game-form">

              <input
                type="text"
                placeholder="Search RAWG games..."
                value={rawgSearch}
                onInput={e => setRawgSearch(e.target.value)}
              />

              <button type="submit" disabled={rawgLoading}>
                {rawgLoading ? 'Searching...' : 'Search RAWG'}
              </button>

            </form>

            {/* RAWG Search Results */}
            <div className="rawg-results">

              {rawgResults.map(game => (

                <div className="rawg-result-card" key={game.rawg_id}>

                  {game.cover_image && (
                    <img
                      src={game.cover_image}
                      alt={game.title}
                      className="rawg-cover"
                    />
                  )}

                  <div className="rawg-result-info">

                    <h4>{game.title}</h4>

                    <p>
                      Released: {game.release_date || 'Unknown'}
                    </p>

                    <button
                      type="button"
                      onClick={() => selectRawgGame(game)}
                    >
                      {selectedRawgGame?.rawg_id === game.rawg_id
                        ? 'Selected'
                        : 'Select Game'}
                    </button>

                  </div>

                </div>

              ))}

            </div>

          </div>

          {/* Manual and selected game form */}
          <div className="section-heading">
            <div>
              <p className="eyebrow">ADD A GAME</p>
              <h2>Add a game</h2>
            </div>
          </div>

          <form onSubmit={addGame} className="game-form">

            <input
              type="text"
              placeholder="Enter game title..."
              value={title}
              onInput={e => {
                setTitle(e.target.value);
                setSelectedRawgGame(null);
              }}
              required
            />

            <select
              value={platform}
              onChange={e => setPlatform(e.target.value)}
            >
              <option>PC</option>
              <option>Playstation 5</option>
              <option>Xbox Series X</option>
              <option>Nintendo Switch 2</option>
            </select>

            <select
              value={status}
              onChange={e => setStatus(e.target.value)}
            >
              <option value="backlog">Backlog</option>
              <option value="playing">Playing</option>
              <option value="completed">Completed</option>
              <option value="dropped">Dropped</option>
            </select>

            <button type="submit">
              + Add Game
            </button>

          </form>

          {/* Application messages */}
          {message && (
            <p className="message">{message}</p>
          )}

        </section>

        {/* Personal Game Library */}
        <section className="library-section" id="library">

          <div className="section-heading">

            <div>
              <p className="eyebrow">YOUR LIBRARY</p>
              <h2>My Library</h2>
            </div>

            <input
              className="search"
              type="text"
              placeholder="Search games..."
              value={search}
              onInput={e => setSearch(e.target.value)}
            />

          </div>

          {/* Library game cards */}
          <div className="game-grid">

            {filteredGames.map(item => (

              <div className="game-card" key={item.id}>

                <div className="game-art"></div>

                <div className="game-info">

                  <h3>
                    {item.game?.title || 'Unknown Game'}
                  </h3>

                  <p>{item.platform}</p>

                  <label>Status</label>

                  <select
                    value={item.status}
                    onChange={e =>
                      updateStatus(item.id, e.target.value)
                    }
                  >
                    <option value="backlog">Backlog</option>
                    <option value="playing">Playing</option>
                    <option value="completed">Completed</option>
                    <option value="dropped">Dropped</option>
                  </select>

                  <button
                    className="delete-button"
                    onClick={() => deleteGame(item.id)}
                  >
                    Remove Game
                  </button>

                </div>

              </div>

            ))}

          </div>

          {/* Empty library message */}
          {filteredGames.length === 0 && (
            <div className="empty-state">
              <h3>Your library is empty.</h3>
              <p>Add a game to get started!</p>
            </div>
          )}

        </section>

      </main>

    </div>
  );
}

export default App;

